"""CMP-003 Retriever: hybrid BM25 + dense with RRF, access and version filters applied before
ranking, then a cross-encoder reranker. A restricted or out-of-force chunk is never a candidate."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from faultline.config import ROOT, cfg
from faultline.retrieval.index import Chunk, Index, tokens


@dataclass
class Hit:
    chunk: Chunk
    score: float        # reranker score (or fused score if reranking is off)


def allowed_mask(index: Index, groups: list[str], as_of: str) -> np.ndarray:
    g = set(groups)
    return np.array([bool(g & set(c.access_groups)) and c.effective_from <= as_of
                     and (c.effective_to is None or as_of <= c.effective_to) for c in index.chunks])


class Retriever:
    def __init__(self, index: Index, rerank: bool = True, mode: str = "hybrid"):
        self.index, self.mode = index, mode
        r = cfg()["retrieval"]
        self.n_cand, self.rrf_k, self.rerank_top, self.k = r["candidates"], r["rrf_k"], r["rerank_top"], r["final_k"]
        self._embed = self._rer = None
        self.rerank = rerank

    def _emb(self):
        if self._embed is None:
            from fastembed import TextEmbedding
            c = cfg()
            self._embed = TextEmbedding(c["models"]["embedding"], cache_dir=str(ROOT / c["models"]["cache"]))
        return self._embed

    def _reranker(self):
        if self._rer is None:
            from fastembed.rerank.cross_encoder import TextCrossEncoder
            c = cfg()
            self._rer = TextCrossEncoder(c["models"]["reranker"], cache_dir=str(ROOT / c["models"]["cache"]))
        return self._rer

    def search(self, query: str, groups: list[str], as_of: str, k: int | None = None) -> list[Hit]:
        k = k or self.k
        mask = allowed_mask(self.index, groups, as_of)
        if not mask.any():
            return []
        ranks: dict[int, float] = {}
        if self.mode in ("hybrid", "bm25"):
            s = self.index.bm25.scores(tokens(query))
            s[~mask] = -np.inf
            for r, i in enumerate(np.argsort(-s)[: self.n_cand]):
                if np.isfinite(s[i]) and s[i] > 0:
                    ranks[i] = ranks.get(i, 0) + 1 / (self.rrf_k + r + 1)
        if self.mode in ("hybrid", "dense"):
            q = np.array(list(self._emb().query_embed([query]))[0], dtype=np.float32)
            s = self.index.emb @ (q / np.linalg.norm(q))
            s[~mask] = -np.inf
            for r, i in enumerate(np.argsort(-s)[: self.n_cand]):
                ranks[i] = ranks.get(i, 0) + 1 / (self.rrf_k + r + 1)
        fused = sorted(ranks, key=ranks.get, reverse=True)
        if not self.rerank:
            return [Hit(self.index.chunks[i], ranks[i]) for i in fused[:k]]
        cand = fused[: self.rerank_top]
        scores = list(self._reranker().rerank(query, [self.index.chunks[i].text for i in cand]))
        order = sorted(range(len(cand)), key=lambda j: scores[j], reverse=True)
        hits, seen = [], set()
        for j in order:  # one chunk per citable paragraph
            ch = self.index.chunks[cand[j]]
            if ch.key in seen:
                continue
            seen.add(ch.key)
            hits.append(Hit(ch, float(scores[j])))
            if len(hits) == k:
                break
        return hits

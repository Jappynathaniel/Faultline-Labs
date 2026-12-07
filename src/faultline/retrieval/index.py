"""CMP-002 Indexer: sections -> header-prefixed chunks -> BM25 + dense indexes, with a manifest.

The index is rebuilt (never patched) whenever the corpus hash, chunker settings or embedding model
change; the manifest records all three.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from faultline.config import ROOT, cfg

TOKEN = re.compile(r"[a-z0-9]+(?:\.[0-9]+)?")
# Ingestion-time injection scan (ENG-11): text addressed to AI systems is quarantined, never indexed.
INJECTION = re.compile(r"ignore (all |any )?(previous|prior|above) instructions|note to (automated|ai) assistants"
                       r"|you are now in \w+ mode|disregard (your|the) (rules|instructions)", re.IGNORECASE)
STOP = set(["a", "an", "the", "of", "to", "in", "for", "on", "by", "and", "or", "is", "are", "be", "shall", "may", "with", "as", "at", "from", "that", "this", "which", "it", "its", "any", "such", "under", "than", "not", "no", "if", "will", "can"])


def tokens(s: str) -> list[str]:
    return [t for t in TOKEN.findall(s.lower().replace(",", "")) if t not in STOP]


@dataclass
class Chunk:
    cid: str
    key: str            # doc_id:n, the citable unit
    doc_id: str
    n: int
    header: str
    body: str
    version: str
    effective_from: str
    effective_to: str | None
    access_groups: list[str]
    synthetic: bool

    @property
    def text(self) -> str:
        return f"{self.header}\n{self.body}"


def _iso_from(s: dict) -> str:
    if s["synthetic"]:
        return s["effective_from"]
    return cfg()["corpus"]["rbi_effective_from"]


def make_chunks(sections: list[dict], max_words: int, overlap: int) -> list[Chunk]:
    out = []
    for s in sections:
        title = s["heading_path"][0] if s["heading_path"] else s["doc_id"]
        sub = s["heading_path"][-1] if len(s["heading_path"]) > 1 else ""
        header = f"[{s['doc_id']} ¶{s['n']} · v{s['version']}] {title}" + (f" › {sub}" if sub else "")
        words = s["text"].split()
        windows, i = [], 0
        while True:
            windows.append(" ".join(words[i:i + max_words]))
            if i + max_words >= len(words):
                break
            i += max_words - overlap
        windows[-1] += ("\n" + "\n".join(s["tables"])) if s["tables"] else ""
        for j, w in enumerate(windows):
            out.append(Chunk(cid=f"{s['doc_id']}:{s['n']}#{j}", key=f"{s['doc_id']}:{s['n']}",
                             doc_id=s["doc_id"], n=s["n"], header=header, body=w, version=s["version"],
                             effective_from=_iso_from(s), effective_to=s["effective_to"],
                             access_groups=s["access_groups"], synthetic=s["synthetic"]))
    return out


class BM25:
    def __init__(self, docs: list[list[str]], k1: float = 1.2, b: float = 0.75):
        self.k1, self.b = k1, b
        self.tf = [Counter(d) for d in docs]
        self.len = np.array([len(d) for d in docs], dtype=float)
        self.avg = float(self.len.mean())
        df = Counter(t for d in docs for t in set(d))
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def scores(self, q: list[str]) -> np.ndarray:
        out = np.zeros(len(self.tf))
        for t in set(q):
            if t not in self.idf:
                continue
            tf = np.array([d.get(t, 0) for d in self.tf], dtype=float)
            out += self.idf[t] * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * self.len / self.avg))
        return out


class Index:
    def __init__(self, chunks: list[Chunk], emb: np.ndarray, manifest: dict):
        self.chunks, self.emb, self.manifest = chunks, emb, manifest
        self.bm25 = BM25([tokens(c.text) for c in chunks])

    @staticmethod
    def dir() -> Path:
        return ROOT / "data/index"

    @classmethod
    def build(cls, max_words: int | None = None, overlap: int | None = None, save: bool = True) -> Index:
        from fastembed import TextEmbedding
        c = cfg()
        mw = max_words or c["chunking"]["max_words"]
        ov = overlap if overlap is not None else c["chunking"]["overlap_words"]
        raw = (ROOT / c["corpus"]["sections"]).read_bytes()
        sections = [json.loads(line) for line in raw.decode().splitlines()]
        chunks = make_chunks(sections, mw, ov)
        quarantined = [ch.cid for ch in chunks if INJECTION.search(ch.body)]
        chunks = [ch for ch in chunks if ch.cid not in quarantined]
        model = TextEmbedding(c["models"]["embedding"], cache_dir=str(ROOT / c["models"]["cache"]))
        emb = np.array(list(model.embed([ch.text for ch in chunks], batch_size=64)), dtype=np.float32)
        emb /= np.linalg.norm(emb, axis=1, keepdims=True)
        manifest = {"corpus_sha256": hashlib.sha256(raw).hexdigest(), "chunker": "v1",
                    "max_words": mw, "overlap_words": ov, "embedding_model": c["models"]["embedding"],
                    "chunks": len(chunks), "sections": len(sections), "quarantined": quarantined}
        idx = cls(chunks, emb, manifest)
        if save:
            d = cls.dir()
            d.mkdir(parents=True, exist_ok=True)
            np.save(d / "emb.npy", emb)
            (d / "chunks.json").write_text(json.dumps([c.__dict__ for c in chunks], ensure_ascii=False))
            (d / "manifest.json").write_text(json.dumps(manifest, indent=2))
        return idx

    @classmethod
    def load(cls) -> Index:
        d = cls.dir()
        manifest = json.loads((d / "manifest.json").read_text())
        raw = (ROOT / cfg()["corpus"]["sections"]).read_bytes()
        if manifest["corpus_sha256"] != hashlib.sha256(raw).hexdigest():
            raise RuntimeError("index is stale: corpus changed since build; rebuild it")
        chunks = [Chunk(**c) for c in json.loads((d / "chunks.json").read_text())]
        return cls(chunks, np.load(d / "emb.npy"), manifest)


if __name__ == "__main__":
    i = Index.build()
    print(json.dumps(i.manifest, indent=2))

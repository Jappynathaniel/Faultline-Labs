#!/usr/bin/env python3
"""ENG-4.2 steps 4-6 on the DEV split only: chunk size, hybrid vs single method, reranker on/off.
Writes experiments/retrieval_ablation.json and appends a registry line."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from faultline.config import cfg  # noqa: E402
from faultline.retrieval.index import Index  # noqa: E402
from faultline.retrieval.retrieve import Retriever  # noqa: E402

cases = [json.loads(line) for line in (ROOT / "evals/golden/WO-2026-001/dev/cases.jsonl").open()]
ans = [c for c in cases if c["expected"] == "answer"]


def recall(r: Retriever, k: int = 5) -> float:
    hit = 0
    for c in ans:
        keys = [h.chunk.key for h in r.search(c["question"], cfg()["roles"][c["role"]], c["as_of"] or "2026-12-06", k=k)]
        hit += all(g in keys for g in c["gold"])
    return round(hit / len(ans), 3)


res = {"n_answerable_dev": len(ans)}
for mw in (150, 220, 350):
    idx = Index.build(max_words=mw, overlap=40, save=False)
    res[f"chunk{mw}"] = {m: recall(Retriever(idx, rerank=False, mode=m)) for m in ("bm25", "dense", "hybrid")}
    res[f"chunk{mw}"]["hybrid+rerank"] = recall(Retriever(idx, rerank=True, mode="hybrid"))
    print(mw, res[f"chunk{mw}"], flush=True)
(ROOT / "experiments/retrieval_ablation.json").write_text(json.dumps(res, indent=2))
with (ROOT / "experiments/registry.jsonl").open("a") as f:
    f.write(json.dumps({"wo": "WO-2026-001", "system": "retrieval-ablation", "split": "dev", "recall@5": res}) + "\n")

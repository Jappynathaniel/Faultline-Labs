"""Retrieval eval for WO-2026-003 (ENG-4.2 steps 4-6): evidence-page recall@k and MRR, scoped to the named filing.

Dev only. The locked test split is scored once, at G5, by the accountable person (rule 2), through
`--locked-run`, which refuses a second run.

    python evals/filings/retrieval_eval.py --mode bm25 --max-words 100000 --label B0-nonAI   # non-AI baseline
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "evals/filings")]
from common import GOLDEN, load_cases, wilson

from faultline.filings.ingest import build_index, load_index
from faultline.filings.pipeline import top_pages
from faultline.retrieval.retrieve import Retriever


def pages_ranked(r: Retriever, q: str, doc: str, k: int, route: bool) -> list[int]:
    return [h.chunk.n for h in top_pages(r, q, doc, k, route=route)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", default="hybrid", choices=["bm25", "dense", "hybrid"])
    ap.add_argument("--rerank", action="store_true")
    ap.add_argument("--max-words", type=int, default=350)
    ap.add_argument("--route", action="store_true", help="CMP-010 statement router")
    ap.add_argument("--label", default="")
    ap.add_argument("--locked-run", action="store_true", help="G5 only, accountable person: score the locked test split once")
    a = ap.parse_args()
    split = "dev"
    if a.locked_run:
        marker = GOLDEN / f"test-retrieval-{a.label or a.mode}.ran"
        if marker.exists():
            sys.exit(f"refused: {marker.name} exists; the locked test split is scored once (rule 2)")
        split = "test"
    try:
        idx = load_index(a.max_words)
    except FileNotFoundError:
        idx = build_index(a.max_words, 50, dense=a.mode != "bm25")
    r = Retriever(idx, rerank=a.rerank, mode=a.mode)
    rows, hit1, hit5, rr = [], 0, 0, 0.0
    for c in load_cases(split):
        ranked = pages_ranked(r, c["question"], c["doc"], 5, a.route)
        gold = set(c["evidence_pages"])
        first = next((i for i, p in enumerate(ranked) if p in gold), None)
        hit1 += first == 0
        hit5 += first is not None
        rr += 1 / (first + 1) if first is not None else 0
        rows.append({"id": c["id"], "type": c["type"], "gold": sorted(gold), "ranked": ranked, "rank": first})
    n = len(rows)
    by_type = {t: round(sum(x["rank"] is not None for x in rows if x["type"] == t)
                        / sum(x["type"] == t for x in rows), 3) for t in sorted({x["type"] for x in rows})}
    rep = {"split": split, "mode": a.mode, "rerank": a.rerank, "route": a.route, "max_words": a.max_words, "n": n,
           "recall@1": round(hit1 / n, 3), "recall@5": round(hit5 / n, 3), "recall@5_ci": wilson(hit5, n),
           "mrr@5": round(rr / n, 3), "recall@5_by_type": by_type,
           "index": {k: v for k, v in idx.manifest.items() if k != "quarantined"}}
    name = (f"{dt.date.today()}-retrieval-{split}-{a.mode}{'-rerank' if a.rerank else ''}{'-route' if a.route else ''}-w{a.max_words}"
            f"{('-' + a.label) if a.label else ''}")
    out = ROOT / "runs/WO-2026-003" / name
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(rep, indent=2))
    (out / "cases.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    with (ROOT / "experiments/registry.jsonl").open("a") as f:
        f.write(json.dumps({"run_id": name, "work_order": "WO-2026-003", "component": "CMP-006+CMP-003",
                            "kind": "retrieval", "date": str(dt.date.today()),
                            **{k: rep[k] for k in ("split", "mode", "rerank", "max_words", "n", "recall@1",
                                                   "recall@5", "mrr@5")},
                            "corpus_sha256": idx.manifest["corpus_sha256"]}) + "\n")
    if a.locked_run:
        marker.write_text(name + "\n")
    print(json.dumps({k: rep[k] for k in ("split", "mode", "rerank", "max_words", "n", "recall@1", "recall@5",
                                          "recall@5_ci", "mrr@5", "recall@5_by_type")}))


if __name__ == "__main__":
    main()

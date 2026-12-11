"""ENG-9.2 for WO-2026-002: split the FinanceBench open-source sample into dev/test (seeded, stratified by
question_type) and write grading keys only (no questions or evidence text: the dataset isn't redistributed).

Usage: python scripts/build_fb_golden.py [--raw data/raw/financebench/financebench_open_source.jsonl]
"""
from __future__ import annotations

import argparse
import json
import random
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evals/golden/WO-2026-002"
SEED = 20261206
DEV_PER_TYPE = 10
# A "numeric" gold answer is a single figure, optionally with $, %, sign, parentheses, a unit word.
NUMERIC = re.compile(r"^\s*\(?-?\$?\s*-?[\d,]*\.?\d+\s*%?\)?\s*(million|billion|thousand|times|x)?\s*\.?\s*$", re.IGNORECASE)


def gold_value(ans: str) -> float | None:
    if not NUMERIC.match(ans):
        return None
    s = ans.replace(",", "").replace("$", "")
    v = float(re.search(r"-?\d*\.?\d+", s).group(0))
    if "(" in s and ")" in s:
        v = -abs(v)
    return v


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=str(ROOT / "data/raw/financebench/financebench_open_source.jsonl"))
    a = ap.parse_args()
    rows = [json.loads(line) for line in Path(a.raw).read_text().splitlines()]
    by_type = defaultdict(list)
    for r in sorted(rows, key=lambda r: r["financebench_id"]):
        by_type[r["question_type"]].append(r)
    rng = random.Random(SEED)
    split = {}
    for t, rs in sorted(by_type.items()):
        ids = [r["financebench_id"] for r in rs]
        rng.shuffle(ids)
        for i, fid in enumerate(ids):
            split[fid] = "dev" if i < DEV_PER_TYPE else "test"
    for part in ("dev", "test"):
        d = OUT / part
        d.mkdir(parents=True, exist_ok=True)
        keys = []
        for r in rows:
            if split[r["financebench_id"]] != part:
                continue
            v = gold_value(r["answer"])
            keys.append({"id": r["financebench_id"], "doc": r["doc_name"], "type": r["question_type"],
                         "gold_class": "numeric" if v is not None else "text", "gold_value": v,
                         "gold_percent": "%" in r["answer"],
                         "evidence_pages": sorted({int(e["evidence_page_num"]) for e in r["evidence"]})})
        (d / "keys.jsonl").write_text("".join(json.dumps(k) + "\n" for k in keys))
        n_num = sum(k["gold_class"] == "numeric" for k in keys)
        print(f"{part}: {len(keys)} cases, {n_num} numeric, {len(keys) - n_num} text")


if __name__ == "__main__":
    main()

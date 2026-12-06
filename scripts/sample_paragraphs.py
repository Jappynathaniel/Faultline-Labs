#!/usr/bin/env python3
"""Seeded, stratified random sample of RBI paragraphs for golden-set v2 (removes author selection bias).

  python scripts/sample_paragraphs.py [--n 80] [--seed 20261206]
Skips paragraphs already used as gold in v1, definitions, repeal clauses, and paragraphs under 25 words.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import random
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=80)
ap.add_argument("--seed", type=int, default=20261206)
ap.add_argument("--chars", type=int, default=420)
a = ap.parse_args()

spec = importlib.util.spec_from_file_location("c", ROOT / "evals/golden/WO-2026-001/source/cases.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
used = {g for c in m.CASES for g in c[4]}

by_doc = defaultdict(list)
for line in (ROOT / "data/processed/sections.jsonl").open():
    s = json.loads(line)
    key = f"{s['doc_id']}:{s['n']}"
    words = len(s["text"].split())
    path = " ".join(s["heading_path"]).lower()
    if s["synthetic"] or key in used or words < 25 or re.search(r"definition|repeal|short title|applicab|interpretation", path):
        continue
    by_doc[s["doc_id"]].append(s)

rng = random.Random(a.seed)
total = sum(len(v) for v in by_doc.values())
picked = []
for doc, secs in sorted(by_doc.items()):
    k = max(4, round(a.n * len(secs) / total))
    picked += rng.sample(secs, min(k, len(secs)))
for s in picked:
    t = s["text"] + (" TABLE: " + " / ".join(s["tables"])[:300] if s["tables"] else "")
    print(f"[{s['doc_id']}:{s['n']}] {t[:a.chars]}\n")
print(f"# sampled {len(picked)} of {total} eligible paragraphs, seed {a.seed}")

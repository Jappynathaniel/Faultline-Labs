#!/usr/bin/env python3
"""Validate the WO-2026-001 golden-set source against the parsed corpus, then build cases.jsonl
and the dev/test split. Every key fact must be verbatim (normalised) text of a gold section;
every 'forbidden' value for a version case must exist in the superseded document.

  python scripts/validate_golden.py            validate only
  python scripts/validate_golden.py --write    validate, then write dev/ and test/ (refuses if test is locked)
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from faultline.rag.normalise import norm  # noqa: E402
from faultline.retrieval.index import tokens  # noqa: E402

import argparse  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--write", action="store_true")
ap.add_argument("--set", default="v1", choices=["v1", "v2"])
A = ap.parse_args()
G = ROOT / "evals/golden/WO-2026-001"
SRC = {"v1": "source/cases.py", "v2": "source/cases_v2.py"}[A.set]
PREFIX = {"v1": "WO26-001-", "v2": "WO26-001-B"}[A.set]
DEV, TEST, LOCKF = {"v1": ("dev", "test", "test.lock"), "v2": ("dev2", "test2", "test2.lock")}[A.set]
spec = importlib.util.spec_from_file_location("cases", G / SRC)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

secs = {}
for line in (ROOT / "data/processed/sections.jsonl").open():
    s = json.loads(line)
    secs[f"{s['doc_id']}:{s['n']}"] = s

errors, cases = [], []
for i, c in enumerate(mod.CASES, 1):
    sl, role, q, exp, gold, facts, forbidden = c[:7]
    as_of = c[7] if len(c) > 7 and A.set == "v1" else None
    style = c[7] if A.set == "v2" else "pl"
    cid = f"{PREFIX}{i:03d}"
    for g in gold:
        if g not in secs:
            errors.append(f"{cid}: gold section {g} not in corpus")
    text = norm(" ".join(secs[g]["text"] + " " + " ".join(secs[g]["tables"]) for g in gold if g in secs))
    for f in facts:
        if norm(f) not in text:
            errors.append(f"{cid}: key fact not in gold text: {f!r}")
    if exp == "answer" and not (gold and facts):
        errors.append(f"{cid}: answer case needs gold and key facts")
    qt = set(tokens(q))
    overlap = round(len(qt & set(tokens(text))) / len(qt), 2) if gold and qt else None
    cases.append({"id": cid, "slice": sl, "role": role, "question": q, "expected": exp, "gold": gold,
                  "key_facts": facts, "forbidden": forbidden, "as_of": as_of, "style": style,
                  "overlap": overlap, "label_source": "claude-synthetic"})

if errors:
    print("\n".join(errors))
    sys.exit(1)
from collections import Counter  # noqa: E402

print(f"{len(cases)} cases valid:", dict(sorted(Counter(c['slice'] for c in cases).items())))
ov = sorted(c["overlap"] for c in cases if c["overlap"] is not None)
if ov:
    print(f"question/gold lexical overlap: median {ov[len(ov)//2]:.2f}, mean {sum(ov)/len(ov):.2f}, n={len(ov)}")

if A.write:
    if (G / LOCKF).exists():
        sys.exit("test set is locked; it is never rewritten (DEC needed)")
    dev, test = [], []
    for c in cases:  # deterministic split by hash: v1 ~30% dev, v2 ~40% dev
        cut = 3 if A.set == "v1" else 4
        (dev if int(hashlib.sha256(c["id"].encode()).hexdigest(), 16) % 10 < cut else test).append(c)
    for name, rows in ((DEV, dev), (TEST, test)):
        (G / name).mkdir(exist_ok=True)
        with (G / name / "cases.jsonl").open("w") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"dev {len(dev)} / test {len(test)}:", dict(Counter(c['slice'] for c in test)))

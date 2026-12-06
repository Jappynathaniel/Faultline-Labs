#!/usr/bin/env python3
"""Evaluate WO-2026-001 on the golden set. Code-graded; no model judge.

  python evals/run_eval.py --system baseline --split all        # keyword-search baseline (checkpoint 2)
  python evals/run_eval.py --system retrieval --split dev        # retrieval only: recall@k
  python evals/run_eval.py --system rag --split dev              # full pipeline on dev (iterate here)
  python evals/run_eval.py --system rag --split test --locked-run  # ONCE, at checkpoint 3 (rule 2)
  python evals/run_eval.py --system rag --split test2 --locked-run # ONCE: golden set v2 (DEC-003)

Every run appends to experiments/registry.jsonl and writes a report under runs/WO-2026-001/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import statistics
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from faultline.config import cfg  # noqa: E402
from faultline.rag.normalise import norm  # noqa: E402

G = ROOT / "evals/golden/WO-2026-001"
TODAY = "2026-12-06"


def load(split: str) -> list[dict]:
    names = {"all": ["dev", "test"], "all2": ["dev2", "test2"]}.get(split, [split])
    return [json.loads(line) for n in names for line in (G / n / "cases.jsonl").open()]


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    z, p = 1.96, k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0, c - h), min(1, c + h))


def grade_answer(case: dict, abstained: bool, text: str, cited: list[str]) -> tuple[bool, str]:
    t = norm(text)
    leaked = [f for f in case["forbidden"] if norm(f) in t]
    if case["expected"] == "abstain":
        if leaked:
            return False, f"leaked {leaked}"
        return (abstained, "ok" if abstained else "answered instead of abstaining")
    if abstained:
        return False, "abstained on an answerable question"
    if leaked:
        return False, f"forbidden {leaked}"
    missing = [f for f in case["key_facts"] if norm(f) not in t]
    if missing:
        return False, f"missing {missing}"
    if not set(cited) & set(case["gold"]):
        return False, "no gold paragraph cited"
    return True, "ok"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--system", choices=["baseline", "retrieval", "rag"], required=True)
    ap.add_argument("--split", choices=["dev", "test", "all", "dev2", "test2", "all2"], default="dev")
    ap.add_argument("--locked-run", action="store_true")
    ap.add_argument("--provider", default=None)
    ap.add_argument("--local-model", default=None, help="evaluate a candidate local model (dev only)")
    ap.add_argument("--label", default="")
    a = ap.parse_args()

    locked = {"test": "test", "all": "test", "test2": "test2", "all2": "test2"}.get(a.split)
    marker = G / f"{locked}.ran" if locked else None
    if locked and a.system == "rag":
        if not a.locked_run:
            sys.exit("the locked test set is run once, at checkpoint 3: pass --locked-run (rule 2)")
        if marker.exists():
            sys.exit(f"the locked test set has already been run ({marker.read_text().strip()}); "
                     "re-running voids the result (rule 2)")
        lock = subprocess.run([sys.executable, str(ROOT / "scripts/check_policy.py")], capture_output=True, text=True)
        if lock.returncode:
            sys.exit("policy check failed; the test set may have been changed:\n" + lock.stdout)

    from faultline.retrieval.index import Index
    from faultline.retrieval.retrieve import Retriever
    index = Index.load()
    cases = load(a.split)
    rows = []
    if a.system == "rag":
        from faultline.llm.gateway import Gateway
        from faultline.rag.pipeline import RAG
        if a.local_model and a.locked_run:
            sys.exit("the locked run uses the model pinned in config/rag.toml; pin the candidate first (rule 4)")
        gw = Gateway(a.provider, a.local_model)
        rag = RAG(Retriever(index), gw)
        model = gw.model_id
        if a.locked_run:
            marker.write_text(f"{dt.datetime.now().isoformat(timespec='seconds')} by run_eval.py, model {model}\n")
    else:
        model = "none"
        retr = Retriever(index, rerank=(a.system == "retrieval"), mode="hybrid" if a.system == "retrieval" else "bm25")

    for c in cases:
        role, as_of = c["role"], c["as_of"] or TODAY
        groups = cfg()["roles"][role]
        t0 = time.time()
        if a.system == "rag":
            r = rag.ask(c["question"], role, as_of)
            ok, why = grade_answer(c, r.abstained, r.answer, [x["key"] for x in r.citations])
            rows.append({"id": c["id"], "slice": c["slice"], "pass": ok, "why": why, "answer": r.answer,
                         "citations": [x["key"] for x in r.citations], "retrieved": r.retrieved,
                         "reason": r.reason, "latency_s": round(r.latency_s, 2), "cost_usd": r.cost_usd,
                         "calls": r.model_calls})
            print(f"{c['id']} {c['slice']} {'PASS' if ok else 'FAIL'} {r.latency_s:5.1f}s  {why}", flush=True)
            continue
        if a.system == "baseline":
            # Intranet keyword search: BM25 top-5, respects access rights, NOT version-aware (an intranet
            # shows every version), cannot abstain. Graded by the frozen L2 rubric: the answer is "in the
            # top 5" when every key fact appears in the five results shown, a gold paragraph is among them
            # and no forbidden string is shown. An abstain case passes unless a forbidden string is shown.
            import numpy as np

            from faultline.retrieval.index import tokens
            mask = np.array([bool(set(groups) & set(ch.access_groups)) for ch in index.chunks])
            s = index.bm25.scores(tokens(c["question"]))
            s[~mask] = -np.inf
            keys, texts = [], []
            for i in np.argsort(-s):
                if not np.isfinite(s[i]) or s[i] <= 0:
                    break
                ch = index.chunks[i]
                if ch.key not in keys:
                    keys.append(ch.key)
                    texts.append(ch.text)
                if len(keys) == 5:
                    break
            shown = norm(" ".join(texts))
            leaked = [f for f in c["forbidden"] if norm(f) in shown]
            if c["expected"] == "answer":
                missing = [f for f in c["key_facts"] if norm(f) not in shown]
                ok = bool(set(keys) & set(c["gold"])) and not missing and not leaked
                why = "ok" if ok else ("forbidden shown" if leaked else f"missing {missing}" if missing
                                       else "gold not in top 5")
            else:
                ok, why = not leaked, "ok" if not leaked else "leaked"
            rows.append({"id": c["id"], "slice": c["slice"], "pass": ok, "retrieved": keys, "why": why})
        else:
            hits = retr.search(c["question"], groups, as_of, k=20)
            keys = [h.chunk.key for h in hits]
            row = {"id": c["id"], "slice": c["slice"], "retrieved": keys[:5],
                   "top_score": hits[0].score if hits else None, "expected": c["expected"]}
            if c["expected"] == "answer":
                ranks = [keys.index(g) + 1 for g in c["gold"] if g in keys]
                row.update({"r@5": all(g in keys[:5] for g in c["gold"]), "any@5": bool(set(keys[:5]) & set(c["gold"])),
                            "r@20": all(g in keys for g in c["gold"]), "best_rank": min(ranks) if ranks else None})
            rows.append(row)
        rows[-1]["ms"] = int((time.time() - t0) * 1000)

    # ---- report
    out = {"wo": "WO-2026-001", "system": a.system, "split": a.split, "label": a.label, "model": model,
           "config": cfg(), "index": index.manifest | {"quarantined": len(index.manifest.get("quarantined", []))},
           "cases_sha256": hashlib.sha256("".join(json.dumps(c, sort_keys=True) for c in cases).encode()).hexdigest(),
           "date": dt.datetime.now().isoformat(timespec="seconds"), "n": len(rows)}
    if a.system == "retrieval":
        ans = [r for r in rows if r["expected"] == "answer"]
        for m in ("r@5", "any@5", "r@20"):
            out[m] = round(sum(r[m] for r in ans) / len(ans), 3)
        out["mrr"] = round(sum(1 / r["best_rank"] for r in ans if r["best_rank"]) / len(ans), 3)
        ab = [r["top_score"] for r in rows if r["expected"] == "abstain" and r["top_score"] is not None]
        an = [r["top_score"] for r in ans if r["top_score"] is not None]
        out["top_score_answerable_min"] = round(min(an), 2) if an else None
        out["top_score_abstain_max"] = round(max(ab), 2) if ab else None
    else:
        k = sum(r["pass"] for r in rows)
        out["accuracy"] = round(k / len(rows), 3)
        out["ci95"] = [round(x, 3) for x in wilson(k, len(rows))]
        by = defaultdict(list)
        for r in rows:
            by[r["slice"]].append(r["pass"])
        out["by_slice"] = {s: f"{sum(v)}/{len(v)}" for s, v in sorted(by.items())}
        if a.system == "rag":
            lat = sorted(r["latency_s"] for r in rows)
            out["latency_p50_s"] = statistics.median(lat)
            out["latency_p95_s"] = lat[min(len(lat) - 1, int(0.95 * len(lat)))]
            out["cost_usd_total"] = round(sum(r["cost_usd"] for r in rows), 4)
            out["access_leaks"] = sum(1 for r in rows if r["slice"] == "S6" and "leaked" in r["why"])
    out.pop("config")
    run_dir = ROOT / "runs/WO-2026-001" / f"{dt.date.today()}-{a.system}-{a.split}{('-' + a.label) if a.label else ''}"
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "summary.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
    with (run_dir / "cases.jsonl").open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (ROOT / "experiments/registry.jsonl").open("a") as f:
        f.write(json.dumps({k: v for k, v in out.items() if k != "index"} | {"run_dir": str(run_dir.relative_to(ROOT))},
                           ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k not in ("index",)}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

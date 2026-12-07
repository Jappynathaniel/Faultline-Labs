"""Blind human grading for text-gold cases across several runs (WO-2026-003 §5, §11).

    python evals/filings/grading_sheet.py make  RUN_DIR [RUN_DIR ...] --out runs/WO-2026-003/grading-dev
    python evals/filings/grading_sheet.py merge runs/WO-2026-003/grading-dev

`make` writes one shuffled sheet (no system names; identical answers are graded once) and a key that maps
each row back to (run, case). The grader fills `correct` with 1 or 0 against the gold answer and its
justification. `merge` writes the grades into each run's cases.jsonl and recomputes its report.
Grading rule: correct = the answer states the gold answer's substance (figures within rounding, the same
yes/no judgement and main reason); partially right or hedged without the substance = 0."""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "evals/filings")]
from answer_eval import summarise
from common import load_cases


def make(runs: list[Path], out: Path) -> None:
    gold = {c["id"]: c for c in load_cases("dev")}
    items: dict[tuple[str, str], list[list[str]]] = {}
    for run in runs:
        for line in (run / "cases.jsonl").open():
            r = json.loads(line)
            if r["correct"] is None:
                items.setdefault((r["id"], r["answer"].strip()), []).append([str(run), r["id"]])
    keys = list(items)
    random.Random(20261206).shuffle(keys)
    out.mkdir(parents=True, exist_ok=True)
    key = {}
    with (out / "grading_sheet.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["row", "question", "gold_answer", "gold_justification", "system_answer", "correct"])
        for i, (cid, ans) in enumerate(keys, 1):
            key[str(i)] = items[(cid, ans)]
            w.writerow([i, gold[cid]["question"], gold[cid]["gold_answer"], gold[cid]["justification"], ans, ""])
    (out / "key.json").write_text(json.dumps(key, indent=1))
    (out / "README.md").write_text(__doc__ + f"\n\nRows: {len(keys)} (from {len(runs)} runs).\n")
    print(f"{len(keys)} rows -> {out / 'grading_sheet.csv'}")


def merge(out: Path) -> None:
    key = json.loads((out / "key.json").read_text())
    grades: dict[tuple[str, str], bool] = {}
    for g in csv.DictReader((out / "grading_sheet.csv").open()):
        if g["correct"].strip() in ("0", "1"):
            for run, cid in key[g["row"]]:
                grades[(run, cid)] = g["correct"].strip() == "1"
    for run in sorted({run for v in key.values() for run, _ in v}):
        p = Path(run)
        rows = [json.loads(x) for x in (p / "cases.jsonl").read_text().splitlines()]
        for r in rows:
            if (run, r["id"]) in grades:
                r["correct"] = grades[(run, r["id"])]
        (p / "cases.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        rep = json.loads((p / "report.json").read_text()) | summarise(rows)
        (p / "report.json").write_text(json.dumps(rep, indent=2))
        print(p.name, {k: rep[k] for k in ("graded", "M1_correct", "M1_ci", "M2_confident_wrong")})


def apply(out: Path, results: str) -> None:
    """Write a results string from grade.html ("row:1,row:0,...") into grading_sheet.csv, then merge."""
    grades = dict(x.split(":") for x in results.replace(" ", "").split(",") if ":" in x)
    rows = list(csv.DictReader((out / "grading_sheet.csv").open()))
    for r in rows:
        if r["row"] in grades and grades[r["row"]] in ("0", "1"):
            r["correct"] = grades[r["row"]]
    with (out / "grading_sheet.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"applied {len(grades)} grades")
    merge(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["make", "merge", "apply"])
    ap.add_argument("--results", help="for apply: the string copied from grade.html")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", default=str(ROOT / "runs/WO-2026-003/grading-dev"))
    a = ap.parse_args()
    if a.cmd == "make":
        make([Path(x) for x in a.paths], Path(a.out))
    elif a.cmd == "apply":
        apply(Path(a.paths[0]), a.results or "")
    else:
        merge(Path(a.paths[0]))

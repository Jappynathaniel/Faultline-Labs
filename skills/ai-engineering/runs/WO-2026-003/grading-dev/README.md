Blind human grading for text-gold cases across several runs (WO-2026-003 §5, §11).

    python evals/filings/grading_sheet.py make  RUN_DIR [RUN_DIR ...] --out runs/WO-2026-003/grading-dev
    python evals/filings/grading_sheet.py merge runs/WO-2026-003/grading-dev

`make` writes one shuffled sheet (no system names; identical answers are graded once) and a key that maps
each row back to (run, case). The grader fills `correct` with 1 or 0 against the gold answer and its
justification. `merge` writes the grades into each run's cases.jsonl and recomputes its report.
Grading rule: correct = the answer states the gold answer's substance (figures within rounding, the same
yes/no judgement and main reason); partially right or hedged without the substance = 0.

Rows: 40 (from 3 runs).

---
description: ENG-9.2 · Build the golden set for a work order and lock its test part
argument-hint: <WO-YYYY-NNN>
---
Run ENG-9.2 (Build a golden set) from `handbook/sop.md` for work order $ARGUMENTS.

1. Open the work order. Confirm L1–L3 (or headings 1–9) are frozen: `work/WO-YYYY-NNN.freeze` exists and `python scripts/check_policy.py` passes. If not, stop.
2. Create `evals/golden/<WO-id>/` with `dev/`, `test/` and `README.md` (sources, slices, labelling guide, coverage table, changelog).
3. Collect **real** inputs from `discovery/examples/` and client data allowed by the data map. Cover normal cases, edge cases, every failure type in L4 and adversarial cases (including prompt injection). Synthetic cases only to fill a named gap, and marked `synthetic: true`.
4. Write the expected output or rubric for each case only where a domain expert's label exists. Where it does not, mark the case `needs_label` and list it; do not label it yourself.
5. Size check: record how many cases each slice needs for the confidence interval to be narrower than the change you need to detect. Say which slices are short.
6. Split: dev (used while building) and test (locked). Then run `python scripts/check_policy.py --lock evals/golden/<WO-id>` to write the hash file. After this, never open or edit `test/` again.
7. Save the coverage table and sizing note in `runs/ENG-9.2/<date>-<WO-id>/`, append to `runs/index.csv`, and stop.

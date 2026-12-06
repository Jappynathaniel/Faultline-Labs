# Golden set · WO-2026-003 (FinanceBench open-source sample)

- **Source:** `patronus-ai/financebench`, `financebench_open_source.jsonl`. There are 150 cases; the questions and answers were written by financial analysts (Patronus AI), not by us. Licence CC BY-NC 4.0, internal evaluation only.
- **Split:** `scripts/build_fb_golden.py`, seed 20261206, stratified by `question_type`.
  - `dev/`: 30 cases (10 per type).
  - `test/`: 120 cases (40 per type), locked by `test.lock`. One run per system, marked `test.ran` and `test-b1.ran`.
- **Files:** each `keys.jsonl` holds grading keys only: id, filing, type, gold class (`numeric` when the gold answer is a single figure), gold value, and the evidence pages (0-based). Questions and gold text are read at run time from `data/raw/financebench/`, which isn't committed.
- **Labels:** external. We have changed none.

## Changelog
- 2026-12-06 · Copied unchanged from WO-2026-002 (withdrawn before any run). The same seed, split and keys; the lock was re-verified. No case from either split has been run by any system.

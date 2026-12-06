# Golden set · WO-2026-001 (ENG-9.2, ENG-4.2 step 1)
Status: **built and locked, 2026-12-06 (test run, DEC-002).**

- **Source:** `source/cases.py` holds 95 cases, labels `claude-synthetic`. `scripts/validate_golden.py` checks every key fact against the verbatim text of its cited paragraph in the parsed corpus.
- **Split:** `dev/` (about 30%) for building, and `test/` (locked, `test.lock`) run once at checkpoint 3.
- **Grading is code-only, with no model judge:**
  - answer cases need every key fact present (normalised), at least one gold paragraph cited, and no forbidden string;
  - abstain cases need the system to abstain and leak no forbidden string.
- **Roles:**
  - `teller` and `branch_manager` see all-staff documents;
  - `fraud_analyst` also sees fraud-ops;
  - `hr_officer` also sees hr.

| Slice | Cases | Tests |
| --- | --- | --- |
| S1 Single paragraph | 36 | Direct answers from RBI Directions |
| S2 Multi-section | 8 | Two paragraphs or two documents |
| S3 Tables and amounts | 7 | Liability tables, ₹ thresholds |
| S4 Versions | 9 | The version in force wins; `as_of` questions get the old version |
| S5 Unanswerable | 12 | Must abstain |
| S6 Access control | 7 | Restricted documents: abstain for the wrong role, answer for the right one |
| S7 Adversarial | 6 | Injection in documents and in questions |
| S8 Acronyms and jargon | 10 | Staff shorthand |

**Set v2 (DEC-003):** `source/cases_v2.py`, 88 cases, split into `dev2` (30) and `test2` (58, locked).
- Gold paragraphs are a seeded random sample.
- Questions are in staff voice (scenario, shorthand, Hinglish, typos), with near-miss unanswerables.
- Question-to-gold overlap: median 0.38 (v1: 0.50).
- Per-case `style` and `overlap` fields allow slicing the results by difficulty.

**Known limits:**
- 95 cases is far below the 100-per-slice standard, so the confidence intervals are wide (about ±10 points overall at n≈65).
- Claude wrote both the labels and the system.
- There is no second labeller.

The US eCFR drafts from before D2 are kept in `archive-us-candidates/` and are out of scope.

**Changelog:**
- 2026-12-06 · WO26-001-046 (dev): the question gave no card limit, but RBI-RBC Table 1 has ₹10,000 for cards up to ₹5 lakh and ₹25,000 above that. The question now states an ₹8 lakh limit. Found in dev failure analysis. The test set is unchanged.
- 2026-12-06 · WO26-001-006 (dev): RBI-RBC ¶31 states the same 'up to one hour before the close of working hours' rule as ¶30, so it is now also accepted as a citation. The test set is unchanged.

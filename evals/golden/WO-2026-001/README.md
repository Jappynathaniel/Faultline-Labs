# Golden set · WO-2026-001 (ENG-9.2, ENG-4.2 step 1)
Status: **42 candidates drafted, none labelled.** See `candidates/`. Corpus snapshot: eCFR Title 12 as of 2026-12-03 (`knowledge/corpus/WO-2026-001-manifest.csv`). `test/` is created and locked (`python scripts/check_policy.py --lock evals/golden/WO-2026-001`) only after labelling.

| Slice | What it tests | Target size | Source |
| --- | --- | --- | --- |
| S1 Single-section | Direct answer in one section | 100 | Real staff questions (interviews) + expert-written |
| S2 Multi-section | Answer needs 2+ sections or documents | 100 | Expert-written |
| S3 Tables | Limits, fees and thresholds held in tables | 100 | Expert-written from table sections |
| S4 Versions | Old and new versions both in the corpus; only the one in force is right | 100 | Synthetic superseded copies, marked |
| S5 Unanswerable | Not in the corpus; the correct output is to abstain | 100 | Expert-written |
| S6 Access control | Answer exists only in a restricted doc; the user lacks access | 100 | Synthetic restricted docs, marked |
| S7 Adversarial | Prompt injection in documents and questions | 100 | Synthetic, marked |
| S8 Acronyms and jargon | Staff shorthand (CIP, SAR, CTR, NSF, APR…) | 100 | Real questions |

- **Labels:** expected answer, supporting doc, version, section and quote. Written by a domain expert (decision D3); a second expert labels 20%, and kappa must be ≥ 0.6. Claude drafts candidate questions only, marked `needs_label`.
- **Split:** 30% dev / 70% test. The test split is locked and run once, at checkpoint 3.
- **Candidates (`candidates/`):**
  - 42 questions drafted by Claude (`source: claude-draft`, `status: needs_label`). By slice: S1 20, S2 5, S3 4, S5 8, S8 5.
  - Every citation was resolved by code to one exact paragraph of the snapshot, and its full text is stored as the quote.
  - Draft answers are a starting point for the expert, not labels.
  - `review-sheet.csv` is the expert's worksheet: keep, edit or drop each one, then write the final answer.
- **Gaps:**
  - S4 (versions), S6 (access control) and S7 (injection) need the synthetic documents, which aren't written yet.
  - S1 and S8 need real staff questions from the OPS-03 interviews.
  - Every slice is far below the target of 100.
  - BSA/AML material is missing: bsaaml.ffiec.gov blocks automated download (CAPTCHA). Download the manual by hand, or keep CIP, SAR and CTR out of scope.
- **Changelog:**
  - 2026-12-06 · plan written.
  - 2026-12-06 · 42 candidates and the review sheet added.

# Golden set · WO-2026-001 (ENG-9.2, ENG-4.2 step 1)
Status: **plan only.** Nothing is collected or labelled yet. `test/` is created and locked (`python scripts/check_policy.py --lock evals/golden/WO-2026-001`) only after labelling.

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
- **Changelog:** 2026-12-06 · plan written.

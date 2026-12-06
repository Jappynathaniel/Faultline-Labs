# ENG-4.2 step 3 · Parse report · filings
- 84 filings → 12,013 pages; 65 empty (image-only pages; counted, not OCR'd, out of scope).
- **Alignment check (stronger than the required 10-document sample):** every one of the 189 FinanceBench evidence items was compared with our page text at the same 0-based page.
  - Token recall ≥ 0.8 for 179/189; median 1.00.
  - **0 items** match an adjacent page better, so there are no off-by-one errors.
  - The lowest score is 0.60 (BLOCK_2016_10K p67). It's the right page, with some table text ordered differently.
- Evidence: `parse_alignment.json`.

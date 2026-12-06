# ENG-4.2 step 3 · Parse report · filings
- 84 filings → 12,013 pages; 65 empty (image-only pages; counted, not OCR'd, out of scope).
- **Alignment check (stronger than the required 10-document sample):** every one of the 189 FinanceBench evidence items was compared with our page text at the same 0-based page.
  - Token recall ≥ 0.8 for 179/189; median 1.00.
  - **0 items** match an adjacent page better, so there are no off-by-one errors.
  - The lowest score is 0.60 (BLOCK_2016_10K p67). It's the right page, with some table text ordered differently.
- Evidence: `parse_alignment.json`.

# ENG-4.2 step 4 · Chunk size (dev, n = 30, BM25 scoped to the filing)
| max words | chunks | recall@1 | recall@5 | MRR@5 |
|---|---|---|---|---|
| 200 | 42,695 | 0.133 | 0.367 | 0.226 |
| 350 | 24,308 | 0.133 | 0.400 | 0.242 |
| 600 | 16,242 | 0.133 | 0.433 | 0.234 |

- **Choice:** 350, the frozen design value. The differences are within noise at n = 30 (a 95% interval of about ±17 points).
- **Deviation:** the comparison used BM25 only, not the hybrid search. Embedding 24k chunks on a 4-core CPU takes more than 30 minutes per size, so dense embeddings were built only for the chosen size.

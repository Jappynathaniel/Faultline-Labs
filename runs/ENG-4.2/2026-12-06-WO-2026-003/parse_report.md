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

# ENG-4.2 steps 5–7 · Retrieval on dev (n = 30, scoped to the named filing)
| System | recall@1 | recall@5 | 95% CI | MRR@5 | metrics / domain / novel @5 |
|---|---|---|---|---|---|
| BM25 (B0, non-AI) | 0.133 | 0.400 | 0.25–0.58 | 0.242 | 0.2 / 0.3 / 0.7 |
| Dense (bge-small) | 0.300 | 0.467 | 0.30–0.64 | 0.350 | 0.4 / 0.3 / 0.7 |
| Hybrid RRF | 0.233 | 0.500 | 0.33–0.67 | 0.314 | 0.4 / 0.3 / 0.8 |
| Hybrid + reranker | 0.233 | 0.600 | 0.42–0.75 | 0.368 | 0.4 / 0.5 / 0.9 |
| BM25 + router | 0.600 | 0.767 | 0.59–0.88 | 0.672 | 1.0 / 0.7 / 0.6 |
| **Hybrid + reranker + router (chosen)** | **0.667** | **0.867** | 0.70–0.95 | 0.739 | 1.0 / 0.7 / 0.9 |

- Step 5: hybrid is at least as good as either method alone ✓.
- Step 6: the reranker improves recall@5 by +0.10, so it's kept ✓.
- Step 7: query mismatch is shown by the error analysis. 10 of the 12 misses were primary financial statements: the questions name a metric, the pages carry only line items.
  - **Fix:** CMP-010, a metric→statement decision table (`knowledge/rules/metric_statements.csv`) plus code that detects statement titles. It pins up to 2 statement pages.
  - Detection: 10/10 on the dev misses. Label-free check over all 79 filings with statements: 219/226 detected pages carry the statement's signature line items.
  - **Caveat:** the router was designed against these dev misses, so dev recall is optimistic. The locked test is the honest measure.

# OPS-04 step 2 · Assumption map · WO-2026-003
Importance: 1–5 (does the product fail if this is false?). Evidence: 0 none, 1 desk, 2 indirect data, 3 direct.

| # | Assumption | Imp. | Evid. | Planned test |
|---|---|---|---|---|
| A1 | Analysts would use and pay for cited filing Q&A | 5 | 0 | **Riskiest.** 5 analyst interviews and a pilot offer (OPS-03, OPS-14). Not testable in this session |
| A2 | FinanceBench questions represent real analyst questions | 4 | 2 (written by analysts, but a benchmark sample) | Interviews: show 10 questions, ask "would you ask this?" |
| A3 | A 4B open model on CPU can extract the right figure from a layout-text table | 5 | 1 | **Riskiest testable.** Dev eval, metrics-generated slice |
| A4 | Hybrid retrieval with reranking finds the evidence page in the top 5 for ≥ 75% | 5 | 2 (non-AI BM25 dev recall@5 = 0.40) | ENG-4.2 steps 4–6 on dev |
| A5 | Code-computed arithmetic removes calculation errors | 4 | 2 (known LLM arithmetic weakness) | Dev: errors caused by arithmetic should be 0 |
| A6 | Forcing quotes and abstention lowers confident-wrong answers without too many refusals | 4 | 1 | Dev: compare with naive RAG (B1) |
| A7 | Latency under 3 minutes is acceptable to an analyst | 3 | 0 | Interviews; measure p95 |

The three riskiest testable assumptions (A3, A4, A6) each have a dev test planned before the locked run.

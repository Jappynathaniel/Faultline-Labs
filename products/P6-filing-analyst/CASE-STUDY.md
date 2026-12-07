# Filing Analyst: cited, code-checked answers from company filings

**The problem:** credit analysts pull figures and judgements out of 100–300-page filings by hand. A general chatbot answers wrongly or with no source: on FinanceBench, GPT-4-Turbo with shared retrieval was wrong or refused on 81%. An answer an analyst can't trace to a page and a calculation is useless in a credit memo.

**What I built:** a question-answering system over one named filing. It runs fully local: open-weight 4B model, 4-core CPU, $0 per question. Every answer shows:
- the exact quoted lines, with page numbers;
- every calculation, run in **code** (the model never does arithmetic);
- or a refusal that says why it refused.

## Results: FinanceBench held-out test, run once (n = 120)
| System | Correct | Wrong with no warning | Evidence page in the top 5 |
|---|---|---|---|
| Keyword search (Ctrl-F proxy) | — (no answers) | — | 31.7% [24.0–40.4] |
| Naive RAG, same model | [B1_M1] | [B1_M2] | [B1_M3] |
| **Filing Analyst** | **[M1] [CI]** | **[M2] [CI]** | **[M3]** |

- Paired difference against naive RAG: [DIFF] (95% bootstrap interval).
- Traceability: [M4] of shown figures are quoted verbatim from the cited page and computed in code.
- Grading:
  - figure answers are graded by code;
  - text answers by a blind AI grader, which agreed with the code grade 96% of the time (kappa 0.92) on 25 answers where both apply.

## How it works
1. **Ingest:** PDF → page text with table columns preserved → 350-word chunks keyed by page.
2. **Retrieve**, scoped to the named filing:
   - keyword and meaning search, fused, then a cross-encoder reranks;
   - a **statement router** adds the relevant financial-statement page (income, balance sheet or cash flow) for metric questions.
   - On dev this raised evidence-page recall in the top 5 from 40% to 93%.
3. **Answer, quote-first:** the model must quote the lines it uses and write up to 4 named calculations, using a small finance library: CAGR, margin, ratio, % change, average.
4. **Check, in code:**
   - quotes are verbatim (near-misses are snapped to the filing's real text);
   - every operand is in a quote;
   - every figure in the answer is quoted or computed;
   - no "increased from 20.0 to 19.9"-style contradictions.
   - If the model's own arithmetic disagrees with the code, **the code's value is shown, and the answer says so**.
   - One retry with the reasons, then refuse.

## What moved the numbers (dev, n = 30)
| Step | Correct | Wrong with no warning |
|---|---|---|
| Naive RAG baseline | 40% | 60% |
| First full pipeline | 30% | 23% |
| Error analysis: 12 of 14 refusals were the checker being too literal, not fabrication | | |
| Checker v0.4: quote snapping, code-wins, % equivalence, direction check; router fixes | **57%** | **20%** |
| A larger model (7B) instead | worse on every metric | |
| Derive unstated figures from quotes | +1 correct, +2 wrong → rejected | |

## Engineering practice
- **Frozen bar:** success thresholds and kill criteria were written before any code. The test split was locked by hash and run once.
- **Controlled comparisons:**
  - non-AI and naive-RAG baselines are measured on the same cases;
  - every run is in an experiment registry;
  - every decision is in a decision log.
- **Tests:** 65 unit tests, including fixtures that prove invented quotes, invented figures and code injection through calculations stay blocked.
- **Honest limits:**
  - **Latency:** p95 is about 250 s on a 4-core CPU, against a target of 180 s. It needs a GPU.
  - **Scope:** 150 public questions. Text grading is by AI, not by a person.
  - **Data:** FinanceBench is CC BY-NC, so this is internal evaluation only.

## Resume line
> Built a page-cited, code-calculated Q&A system for credit analysts over SEC filings (local 4B model, $0/query). On the FinanceBench held-out set (n=120, run once) it answered **[M1]** correctly with **[M2]** confidently wrong, vs **[B1_M1] / [B1_M2]** for naive RAG on the same model. Raised evidence recall from 32% (keyword search) to **[M3]** with hybrid retrieval and a financial-statement router.

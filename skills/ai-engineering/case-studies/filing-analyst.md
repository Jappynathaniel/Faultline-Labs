# Filing Analyst: cited, code-checked answers from company filings

*Jasper Nathaniel · AI engineering case study · work order `work/WO-2026-003.md`*

**The problem:** credit analysts pull figures and judgements out of 100–300-page filings by hand. A general chatbot answers wrongly or with no source: on FinanceBench, GPT-4-Turbo with shared retrieval was wrong or refused on 81%. An answer an analyst can't trace to a page and a calculation is useless in a credit memo.

**What I built:** a question-answering system over one named filing. It runs fully local: open-weight 4B model, 4-core CPU, $0 per question. Every answer shows:
- the exact quoted lines, with page numbers;
- every calculation, run in **code** (the model never does arithmetic);
- or a refusal that says why it refused.

## Results: FinanceBench dev set, live run (n = 30)
| System | Correct | Wrong with no warning | Evidence page in the top 5 |
|---|---|---|---|
| Keyword search (Ctrl-F proxy) | — (no answers) | — | 40.0% |
| Naive RAG, same model | 40.0% | 60.0% | 40.0% |
| **Filing Analyst (v5)** | **56.7%** [39.2–72.6] | **20.0%** | **93.3%** |

- Paired difference against naive RAG: +16.7 points [−6.7, +40.0] (95% bootstrap interval). The interval includes zero, so on 30 cases the gain in correct answers is not yet proven; the cut in confidently wrong answers (60% to 20%) is the clearer result.
- Traceability: 100% of shown figures are quoted verbatim from the cited page and computed in code.
- **Held-out test:** the locked FinanceBench test split (n = 120) was started and then stopped by me after 4 of 120 cases, because the run had done its job as a process test. **No test result is claimed.** The only test number on record is keyword search: 31.7% [24.0–40.4] of evidence pages in the top 5.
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
| Full pipeline, v3 (first fully graded run) | 33% | 20% |
| Full pipeline, v4 prompt | 30% | 23% |
| Error analysis of the refusals: most were the checker being too literal, not fabrication | | |
| v5: checker v0.4 (quote snapping, code-wins, % equivalence, direction check) and router fixes | **57%** | **20%** |
| A larger model (7B) instead of the 4B | fewer figure answers right (2 of 10 vs 4 of 10), more refusals, slower | |
| Derive unstated figures from quotes | +1 correct, +2 wrong → rejected | |

## Engineering practice
- **Frozen bar:** success thresholds and kill criteria were written before any code. The test split was locked by hash; it was stopped early and no test score is claimed.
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
> Built a page-cited, code-calculated Q&A system for credit analysts over SEC filings (local 4B model, $0/query). On the FinanceBench dev set (n=30) it answered **57%** correctly with **20%** confidently wrong, vs **40% / 60%** for naive RAG on the same model. Raised evidence-page recall@5 from 40% (keyword search) to **93%** with hybrid retrieval, reranking and a financial-statement router.

*Source of every number: `evidence/registry.jsonl` (G4 and G5 entries) and the run reports under `runs/WO-2026-003/`.*

# WO-2026-001 · Checkpoint 3 readiness (test run, DEC-002)
Prepared 2026-12-06 by Claude. **The locked test run and the verdict are the accountable person's decisions.**

## Where things stand

| Check | Result | Evidence |
| --- | --- | --- |
| L1–L3 frozen | Yes (hash file) | `work/WO-2026-001.freeze` |
| Golden set locked | 68 test cases, hashed | `evals/golden/WO-2026-001/test.lock` |
| Baseline (frozen L2 rubric) | **83.2%** on all 95 cases | `runs/WO-2026-001/2026-12-06-baseline-all-l2-rubric/` |
| Retrieval (dev) | recall@5 1.00, MRR 0.84 | `runs/WO-2026-001/2026-12-06-retrieval-dev/` |
| Full system (dev, local Qwen2.5-3B) | **74.1%** (20/27); 0 access leaks; S5 3/3, S6 2/2, S4 2/2 | `runs/WO-2026-001/2026-12-06-rag-dev-v3-quote-first/` |
| Unit tests and policy check | 14 passed / passed | `pytest`, `scripts/check_policy.py` |
| Latency (local CPU) | p50 22.7 s, p95 44.6 s. **Over the 30 s budget** | same run |

## Dev iterations

| Version | Change | Dev accuracy |
| --- | --- | --- |
| v1 | Prompt v1 | 66.7% |
| v2 | Prompt v2: "lead with yes/no" | 51.9% (reverted) |
| v3 | Quote-first answers plus a verbatim-quote verifier | 74.1% |

## Why the remaining dev failures happen
All five are answer-generation errors by a 3B model on CPU, not retrieval errors (recall@5 is 1.00):
- picking the wrong table row (2 cases);
- answering half of a two-part question;
- misreading a conditional rule (the OTP case);
- a two-paragraph answer the verifier correctly blocked.

The guardrails held in every case: no wrong figure got past the verifier unsourced, and no restricted text leaked.

## Kill criterion 1 is close to unwinnable as frozen
The L2 baseline gives keyword search credit whenever the answer appears anywhere in five results a person would have to read, and passes every "should decline" question automatically. Beating 83.2% by 15 points means scoring 98% or more. The system does a different, harder job: it gives one correct, cited answer, declines when it should, and blocks restricted documents. The two metrics are not comparable.

**Proposed OPS-09 change:** the baseline in the work-order template must be graded on the same output the user gets (one answer), not "somewhere in the top 5".

## Recommendation
1. **Don't spend the one locked test run on the 3B local model.** Dev already shows it below baseline and over the latency budget.
2. Add an `ANTHROPIC_API_KEY` as an environment variable in the `faultline-labs` cloud environment and start a new session. Run the dev set on the pinned Claude model (`config/rag.toml`; the gateway switches automatically), confirm it on dev, then do the single locked run:
   `python evals/run_eval.py --system rag --split test --locked-run`
3. Judge kill criterion 1 as written. Record the baseline-design flaw as an OPS-09 change either way.

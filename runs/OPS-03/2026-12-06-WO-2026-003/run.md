# OPS-03 · Discover the real workflow · WO-2026-003

| # | Step | Result | Verify |
|---|---|---|---|
| 1 | Outcome statement | A credit analyst preparing a borrower memo gets each figure or judgement from the filing with its page and arithmetic, and checks it in under a minute instead of finding and computing it by hand. Measured as: share of analyst questions answered correctly and traceably; share answered wrongly without a flag | Actor, behaviour, measure ✓ |
| 2 | ≥ 5 interviews about past behaviour | **0 held.** No access to credit analysts in this session | **FAIL** |
| 3 | ≥ 20 real artifacts | 84 real filings plus 150 analyst-written questions with expert answers (`discovery/examples/WO-2026-003-artifacts.md`). Public documents; no personal data beyond named executives | 234 ✓ |
| 4 | Workflow map | Below. **Desk hypothesis**, not observed: no owner was interviewed | Partial: times are estimates |
| 5 | The AI step | Step 3 (find and extract the figure and its context) plus step 4 (compute the ratio). Evidence: FinanceBench reports that GPT-4-Turbo with retrieval failed 81% of these, so the step is hard and unsolved. Analysts' published questions concentrate there: 50 metrics-generated plus 43 "numerical reasoning" | One step named ✓ |

## Current workflow (hypothesis, to verify in interviews)
| Step | Owner | Est. time per borrower | Notes |
|---|---|---|---|
| 1. Pull the latest 10-K/10-Q/annual report | credit analyst | 5 min | |
| 2. Spread the financials into the bank's template | analyst / spreading team | 1–3 h | often outsourced or semi-automated |
| 3. Find specific figures and disclosures (capex, debt maturities, segment data, one-offs) | analyst | 1–2 h | Ctrl-F through 100 to 300 pages |
| 4. Compute ratios (leverage, coverage, margins, CAGR, working capital) | analyst | 30–60 min | spreadsheet; error-prone |
| 5. Write memo judgements (is margin stable? what drove the change?) | analyst | 1–2 h | needs page citations for review |
| 6. Reviewer or credit committee checks figures | senior / risk | 30 min | finds copy errors |

Workaround cost: an unverified estimate of 3 to 6 analyst-hours per borrower review. **To be replaced by interview data.**

## G1 result
**Not passed:**
- interviews 0/5;
- unprompted pain 0/3;
- workaround not observed;
- artifacts ✓.

Proceeding needs the accountable person's waiver. It's recorded in the evidence registry as *not passed, proceeding under test-run mode (DEC-002, DEC-005)*. Until interviews happen, every demand and value claim stays a hypothesis.

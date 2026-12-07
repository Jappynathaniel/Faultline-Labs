# How the Faultline system built WO-2026-003 (P6 Filing analyst)
Run: 2026-12-06 19:22 → 2026-12-07 01:40 (about 6 h 20 m of wall clock, of which about 4 h was CPU-bound eval runs). Performer: Claude. Accountable person: founder.

## 1. Timeline: what each stage cost
| Stage / SOP | Wall clock | Output | Gate |
|---|---|---|---|
| Wrong first frame (WO-2026-002) | 19:22–19:26 (4 min) | Component, lean path, self-frozen | Withdrawn: broke 10 handbook rules (audit in chat; WO-2026-002 §16) |
| Handbook audit and reframe | 19:26–19:33 (7 min) | DEC-004, withdrawal | — |
| S0 · OPS-02 intake | 3 min | Product row; demand 1, fit 2 | **G0**: out-of-strategy. Needed DEC-005 (P6), approved by the accountable person |
| S1 · OPS-03 discovery + compliance file | 3 min (+5 min cause analysis) | Outcome statement, 234 artifacts, workflow hypothesis, compliance file | **G1 FAILED** (0/5 interviews). Cause: no discovery channel into banking. **Waived** by the accountable person |
| S2 · OPS-04 frame | 6 min | Framing page, assumption map, 16-heading WO, non-AI baseline on dev | **G2 passed**: frozen with approval |
| S3 · ENG-9.2 golden set | 2 min (reused) | 30 dev / 120 locked test, coverage and power note | **G3 not passed**: 150 < 200 cases; no second expert. Declared |
| S4 · build: ingest + index | 20:00–20:53 | 12,013 pages; parse check 179/189; 40-min embedding | — |
| S4 · ENG-4.2 retrieval | 20:09–20:53 | B0 0.40 → hybrid 0.50 → rerank 0.60 → **router 0.87** recall@5 | Guardrail M3 ≥ 0.75 met on dev |
| S4 · answer, check, compute | 19:40–01:25 | CMP-007 to CMP-010, 50 tests, 4 prompt versions, 5 dev runs | **G4**: see §3 |

## 2. What the system caught (it worked)
| # | Caught | By |
|---|---|---|
| 1 | Claude framed a commercial product as an internal component, on the lean path | Accountable person ("use all the handbooks properly") + handbook audit |
| 2 | Claude froze a work order itself (forbidden) | The CLAUDE.md "what you never do" list, on re-read |
| 3 | Claude scored the **locked test set** in a baseline command | The environment's safety check blocked it (rule 2). Tooling now guarded |
| 4 | A problem with no evidence of demand (G1) | G1 gate: failed honestly, cause found, waiver recorded |
| 5 | Model invents table rows, unquoted figures, head-arithmetic | CMP-008 checker. **Traceability 1.00 on every run** |
| 6 | Model output truncated → crash | The ENG "defined abstention" rule. Gateway fixed |
| 7 | Baseline accidentally got the new router (stronger than frozen) | Claude's own review of the B1 numbers. Run marked INVALID, rerun, fixture added |

## 3. G4 readiness (dev, n = 30): for the accountable person
| Metric (frozen) | Threshold | B1 naive | v3 | v4 | Status |
|---|---|---|---|---|---|
| M1 correct / all | ≥ 0.45 | numeric 3/10; text not graded | numeric 7/10; text ? | numeric 4/10; text ? | **Needs your 40 grades** (`grading-dev/grading_sheet.csv`) |
| M2 wrong without a flag | ≤ 0.20 | **numeric 7/10** | numeric 1/10 | numeric **0/10** | ✓ (numeric) |
| M3 evidence page recall@5 | ≥ 0.75 | 0.40 | 0.87 | 0.87 | ✓ (dev optimistic: router built on dev misses) |
| M4 traceability | = 1.00 | — | 1.00 | 1.00 | ✓ |
| M5 p95 latency | ≤ 180 s | 77 s | 226 s | 244 s | **✗**: 4-core CPU |
| Abstain rate | report | 0% | 47% | 47% | high |

**Reading.** The product's core claim holds on dev: compared with naive RAG on the same model, wrong figures given without a warning fall from 7/10 to 0–1/10, and every shown figure is traceable to a page and to code arithmetic.
- What doesn't hold yet is **coverage**: about half the questions are refused, so M1 ≥ 0.45 is unlikely unless the text answers grade well.
- M5 fails on this hardware.
- v3 against v4 (7 vs 4 numeric, n = 10) is noise. The text grades decide which goes to the locked test.

**Bottleneck:** the 4B model's ability to copy rows and compose formulas, not the pipeline. On dev, every abstention inspected was a correct block of unverifiable output.

## 4. Handbook changes proposed (OPS-09), from 15 findings
`runs/WO-2026-003/system-findings.md` has the full list. The ones that matter:
1. **Flow label and product lines**: "Product (firm-owned)"; add P6 (change item drafted).
2. **Tooling must enforce what CLAUDE.md says**: `--freeze --by`, a test-split guard in every eval CLI, a check that a Product has a full WO, compliance file and data-register row.
3. **Founder-directed, out-of-strategy items** need a strategy DEC before promotion (OPS-02 step 4b).
4. **CPU budgets**: heading 13 names the target hardware. Embedding and eval CPU time get budgeted.
5. **Baselines are pinned by fixtures**: a component default can't silently strengthen a baseline.
6. **New products**: allow first error analysis on dev outputs (< 100 traces), with ≥ 100 required after launch.

## 5. How easily the manual built it
- **Easy:** the work order forced a definition first, so this time *everything* was defined before code: user, task, metrics, thresholds, kill criteria, baseline.
- **Easy:** gates turned vague worry into specific, recorded failures (G1, G3, M5).
- **Easy:** the run-folder, registry and decision trail let anyone audit every number above.
- **Hard:** the manual assumes access to users (G1) and expert labellers (ENG-9.2/9.3). Without them, the credible core is an external benchmark plus a person grading text.
- **Hard:** the time-boxes assume a GPU or API. On CPU, each dev iteration costs about 1 hour, which caps how many evidence-driven iterations fit in a day.

## 6. Decisions waiting for the accountable person
1. **Grade the 40 rows** in `runs/WO-2026-003/grading-dev/grading_sheet.csv` (1 or 0). The rule is in its README. About 30–40 minutes.
2. **G3**: accept the declared shortfall (150 public cases), or stop.
3. **G4 / which version** goes to the locked test (v3 or v4), after the grades.
4. **G5**: run the locked test (120 cases × 2 systems, about 7–8 CPU-hours here), or move the model to a GPU or API first (a new eval run is needed either way, per rule 4).

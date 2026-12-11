# AI engineering: extra checks at each gate

*Adds to the shared [PLAYBOOK](../../PLAYBOOK.md). Every check here comes from the [Engineering Manual](handbook/engineering-manual.md) and the [SOPs](handbook/sop.md); the SOP id says where the full steps are. Run all commands from this folder.*

| Gate | AI-specific checks (all must pass) | Where the steps are |
| --- | --- | --- |
| 0 · Idea | Row in `intake/register.csv` (`/intake`) | OPS-02 |
| 1 · Problem | 20+ real inputs saved in `discovery/examples/`; rights to use them recorded in `data/register.md` | OPS-03, ENG-1.2 |
| 2 · Frame | Lean work order L1–L3 written (`/work-order`), frozen with `python scripts/check_policy.py --freeze WO-...`; a **non-AI baseline** named; for each step, code vs model vs person chosen (no model where code works) | OPS-04, Builder's Manual Part 1 |
| 3 · Measure | Golden set from real inputs (`/golden-set`): ≥ 50 cases (≥ 200 for a product), test part locked with `python scripts/check_policy.py --lock evals/golden/WO-...`; every AI judge agrees with human labels at kappa ≥ 0.7 on ≥ 50 items; baseline and naive-AI baseline scored on dev | ENG-9.1, 9.2, 9.3 |
| 4 · Skeleton | Every model call goes through `llm/gateway` with a pinned model id, output schema, abstention, timeout and cost cap; prompts are files in `prompts/`; component card written before code (`templates/component-card.md`) | ENG-1.1, ENG-10.1 |
| 5 · Slice | Unit tests on **recorded** model responses (no live calls); one fixture per failure mode (invented quotes, injection, bad JSON); each dev run logged in `experiments/registry.jsonl`; error analysis before any fix; fix the cheapest cause first; never "use a bigger model" without an eval on record | OPS-07 (`/task`), ENG-9.1, ENG-9.4 |
| 6 · Validate | Locked test run once; result with a confidence interval and a paired difference against the baseline; red-team incl. prompt injection; bias by subgroup if it scores or ranks people; p95 latency and cost per task measured; verdict line in `evidence/registry.jsonl` | ENG-9.4, 9.5, 11.1–11.4 |
| 7 · Ship | Model ids pinned (no "latest"); a model swap needs an eval run on record; shadow → canary → general; traces with personal data redacted; per-request and monthly cost caps live; compliance file for the risk class (`compliance/`) | ENG-10.2, 10.4, 10.5, 11.5 |
| 8 · Learn | Weekly review of 20 production traces; drift watch on inputs and scores; each failure becomes a golden-set case or a fixture | OPS-08, ENG-2.3 |

## Run before every commit

```bash
python scripts/check_policy.py
PYTHONPATH=src python -m pytest -q tests/
```

CI (`.github/workflows/policy.yml` at the repo root) runs both on every push.

## Definition of done

Copy the checklist at the end of the [Engineering Manual](handbook/engineering-manual.md#definition-of-done) into every merge to main.

## Pair-programming the path with Claude Code

The [Builder Kit](handbook/builder-kit/README.md) runs the same stages as skills: `frame` → `design` → `skeleton` → `slice` → `build` → `review` → `ship` → `learn`, plus `ai-feature`, `eval-loop` and `ml-model` for AI work.

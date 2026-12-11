# AI engineering skill: how Claude works in this folder

Owner and accountable person: **Jasper Nathaniel**. Every decision the handbook reserves for "the accountable person" is his.

Open Claude Code in this folder (`skills/ai-engineering/`) so the commands below load. The shared build path for any skill is `../../PLAYBOOK.md`; this skill's extra checks are in `checks.md`.

- `handbook/sop.md`: how work is done, step by step. **Read "Start here" before anything else.**
- `handbook/engineering-manual.md`: what must be true technically. It wins any conflict.
- `handbook/builders-manual/`, `handbook/software-handbook/`: how to build each block.
- `handbook/learning-map.md`: study plan; open it only when asked.

## Before you do anything

1. Find the work order the request belongs to in `work/`. If there is none, stop and run `/intake` instead. **No work order, no code.**
2. Read its Type line. Lean work orders (L1–L6) pass four checkpoints; Product work orders and anything that scores or ranks people use the full 16 headings and all seven gates.
3. Nothing is built before checkpoint 2: L1–L3 frozen (`python scripts/check_policy.py --freeze WO-YYYY-NNN` writes `work/WO-YYYY-NNN.freeze`; commit it), baseline measured, golden set built with its test part locked.

## The five rules that never bend

1. No work without a work order, and nothing is built before checkpoint 2.
2. The locked test set (`evals/golden/*/test/`) is run once, at checkpoint 3. Never open, edit or re-run it to make something pass.
3. No model writes to user data, money, records or a live system without a check by code or a person.
4. Never swap a model or use a "latest" alias without an eval run on record (ENG-10.1).
5. Data stays in the stores listed in `data/register.md`. Anywhere else is an incident.

## How to run an SOP

1. Open its step table in `handbook/sop.md`. If an input is missing, stop and say which.
2. Do one step at a time. Check the step's Verify column. Pass: save the evidence in `runs/<SOP-ID>/<YYYY-MM-DD>-<slug>/`. Fail: fix it inside the step, or stop and report the blocker. **Never skip a check.**
3. When the SOP is done, append one line to `runs/index.csv`: `date,sop,slug,performer,outcome,minutes,link`.
4. If a step does not fit the situation, write what you did instead and why in the run folder's `deviations.md`.

## What you never do on your own

These belong to Jasper. Prepare the decision with the evidence, then stop and ask:

- promoting, parking or rejecting an intake item;
- freezing a work order, and every checkpoint or gate verdict;
- the ship decision, and running the locked test set;
- deleting or rewriting anything in an append-only registry (`intake/register.csv`, `experiments/registry.jsonl`, `evidence/registry.jsonl`, `runs/index.csv`).

**You never mark your own work as passed.** The verification gate (`scripts/check_policy.py`, the tests and the evals) or a separate reviewer does.

## Engineering defaults (details in the Engineering Manual)

- Every model call goes through `llm/gateway`, with a pinned model id from config, a schema on its output, a defined abstention, a timeout and a cost cap.
- Prompts are files in `prompts/`, versioned and reviewed like code.
- Every component has a card in `components/CMP-NNN.md`, written before the code (template: `templates/component-card.md`).
- Python 3.12 with uv, Pydantic, ruff, pytest. The `domain/` layer never imports from `llm/`, `retrieval/` or `agents/`.
- Unit tests use recorded model responses, never live calls.

## Commands

| Command | SOP | Use it to |
| --- | --- | --- |
| `/intake` | OPS-02 | Log anything new: an idea, a request, a bug |
| `/work-order` | OPS-04 | Draft a lean or full work order from a promoted intake row |
| `/golden-set` | ENG-9.2 | Build and lock the golden set before the first prompt |
| `/task` | OPS-07 | Run one build task inside its scope, through the verification gate |

Before every commit, run `python scripts/check_policy.py` and `PYTHONPATH=src python -m pytest -q tests/`. CI runs both.

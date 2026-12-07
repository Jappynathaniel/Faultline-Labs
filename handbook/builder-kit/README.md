# Builder Kit: pair-program anything with AI

*The two handbooks, turned into a working flow. You bring the idea and the decisions; the AI brings the typing, the checklists and the discipline. Works for any software project, and for AI and machine-learning products.*

```text
FRAME → DESIGN → SKELETON → [ SLICE → BUILD → REVIEW → SHIP → LEARN ] → repeat
             you approve at the end of each stage
```

## Measured, not claimed
Run 3 times with the kit and 3 times without it on 9 realistic requests, the kit scored **1.00 vs 0.73**. Its gains come from process discipline: it frames before coding (+0.67), writes tests first (+0.50), ships gradually with rollback and a go-ahead (+1.00), and puts evals first on AI features (+0.22). It ties on expert knowledge Claude already has, and stays silent on unrelated questions. Details and limits: [EVALS.md](EVALS.md).

## What's inside
| Skill | Stage | What it does with you |
|---|---|---|
| **`pair`** | Conductor | Reads the project's state files, says which stage you're in, runs the next step. **Start here.** |
| `frame` | 1 | Finds your playbook card, sets the size (S–XL), writes a half-page frame with numbers |
| `design` | 2 | Maps the system onto the reference layers at your size; picks boring tech; writes decision records |
| `skeleton` | 3 | Repo, tooling, tests, CI and the thinnest path deployed, before features |
| `slice` | 4 | Keeps the backlog ordered; proposes the next thin slice with acceptance criteria |
| `build` | 5 | Implements the slice test-first with the handbook default for every building block |
| `review` | 6 | Runs the checks; reviews the diff against the checklist and the traps |
| `secure` | 6 / any | Threat model (STRIDE) + OWASP defaults + privacy, sized to the project |
| `ship` | 7 | Deploy strategy, rollback, monitoring, launch checklist, gradual rollout |
| `learn` | 8 | Measures the outcome, reads errors and feedback, re-orders the backlog |
| `ai-feature` | 5 (AI) | Compute check, golden set, baselines, the 12 AI blocks, the checks layer |
| `eval-loop` | any (AI) | Run → read failures → group → fix cheapest → re-measure, paired |
| `ml-model` | 5 (ML) | Train your own model: labels, leak-free splits, baselines, metrics, serving, drift |
| `debug` | any | Reproduce → evidence → one hypothesis at a time → fix with a regression test |

Each skill carries the handbook sections it needs in its `references/` folder, so it works on its own. The handbooks themselves ([Software Engineering Handbook](../software-handbook/README.md), [Builder's Manual](../builders-manual/README.md)) stay the single source of truth.

## Install

**Claude Code, as a plugin (recommended):**
```text
/plugin marketplace add <path or git URL of this folder>
/plugin install builder-kit@builder-kit
```
Then in any project: `/builder-kit:pair` (or just say "let's build …"; the skills also trigger on their own).

**Claude Code, without the plugin system:** copy the folders in `skills/` into `~/.claude/skills/` (all your projects) or `<project>/.claude/skills/` (one project). Then use `/pair`.

**Any other AI assistant (Codex, Cursor, Copilot, Gemini CLI, Aider…):** copy [`AGENTS.md`](AGENTS.md) and the `skills/` folder into your project. Tell the assistant: "Follow AGENTS.md. We're at stage 1."

## A first session, start to finish
1. In an empty folder, run `/builder-kit:pair` and describe the idea in one sentence.
2. **Frame (~30 min):** it proposes the playbook card and a draft frame; you correct it; you approve. Targets are now frozen.
3. **Design (~30 min):** it maps the system at your size and recommends a stack with reasons; you approve; it writes the decision records.
4. **Skeleton (~half a day):** it sets up the repo, CI and the thinnest path, deployed. You check the URL and the rollback.
5. **Then the loop, one slice at a time:** you pick the slice → it builds test-first and shows the diff → review → you approve the deploy → it measures and re-plans.

## Keeping the kit up to date
After editing either handbook:
```bash
python scripts/sync_references.py          # copy changed sections into the skills
python scripts/sync_references.py --check  # CI: fails if any copy is stale
claude plugin validate .                    # check the plugin and skill files
claude plugin eval . --scaffold --trust-plugin --allow-tools Write Edit --judge-model sonnet  # behaviour, vs no plugin
```

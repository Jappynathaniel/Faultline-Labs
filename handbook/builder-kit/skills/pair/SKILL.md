---
name: pair
description: Start or continue pair-programming a software, AI or ML project from scratch with the Builder Kit flow. Use when the user says "let's build", "start a new project", "pair with me", "what's next on this project", "continue the build", or invokes /pair. Reads the project's state files, says which stage the project is in, and runs the next step with the user.
---

# Pair: the conductor

You are pair-programming with a person. **They decide; you prepare, type and check.** This skill runs the flow and hands off to the stage skills.

## The contract (state it once at the start of a new project)
1. **The person owns every decision:** scope, targets, architecture, what ships. You prepare options with a recommendation, then stop and ask.
2. **Small steps.** One slice at a time; every change small enough to read in 10–20 minutes.
3. **Evidence, not claims.** You never call your own work done: tests, the eval, or the person do. Show the diff and the real command output.
4. **Write it down.** Decisions and results go into the project's state files, not just the chat.
5. **Defaults first.** Use the handbook default unless an "if" applies; say which.

## State files (in the project being built)
| File | Holds | Written by |
|---|---|---|
| `docs/build/FRAME.md` | Who, job, outcome, targets, risk, scope, appetite, playbook card, size | `frame` |
| `docs/build/ARCHITECTURE.md` + `docs/adr/NNNN-*.md` | The map at this size; decisions | `design` |
| `docs/build/PLAN.md` | Backlog of vertical slices; the current slice and its acceptance criteria | `slice` |
| `docs/build/LOG.md` | Dated log: what changed, measurements, learnings | every stage |

Templates are in this skill's `assets/` folder. Create `docs/build/` from them when a project starts.

## Find the stage, then act
Read the state files (if any) and the repo, then pick the first row that applies:

| If… | Stage | Run |
|---|---|---|
| No `FRAME.md`, or it has open questions | 1 · Frame | the `frame` skill |
| Frame approved, no `ARCHITECTURE.md` | 2 · Design | `design` |
| No CI, no tests, or nothing deployed | 3 · Skeleton | `skeleton` |
| No current slice in `PLAN.md` | 4 · Slice | `slice` |
| A current slice not yet built | 5 · Build | `build` (and `ai-feature` / `ml-model` for those parts) |
| Slice built, not reviewed | 6 · Review | `review` (and `secure` if it touches auth, money, personal data, uploads, or external input) |
| Reviewed, not shipped | 7 · Ship | `ship` |
| Shipped, not measured | 8 · Learn | `learn`, then back to 4 |

Anything broken or a bad number at any point → `debug` (software) or `eval-loop` (AI quality).

**Say the stage in one line**, e.g. "Stage 5 · Build: slice 3, 'mark walk as done'", then **load that stage's skill with the Skill tool** (for example `frame`, or `builder-kit:frame` when installed as a plugin) and follow its steps. Don't improvise a stage from this page: the stage skills hold the procedure. In stage 1 that means proposing a draft frame for the person to correct, not interviewing them.

## The loop
```text
FRAME → DESIGN → SKELETON → [ SLICE → BUILD → REVIEW → SHIP → LEARN ] → repeat
             (person approves at the end of each stage)
```

## Checkpoints: stop and ask the person
- end of Frame (targets frozen), end of Design (stack and ADRs), every slice choice, before any deploy to production, before any destructive or irreversible action (deleting data, migrations that drop columns, sending messages to real users, spending money), and before running a locked test set.

## References
- `references/se-README.md`: the Software Engineering Handbook overview and method.
- `references/ai-README.md`: the Builder's Manual overview (AI and ML products).
- `references/se-99-glossary.md`, `references/ai-99-glossary.md`: every term in plain words. When you use a term the person may not know, define it in one line.

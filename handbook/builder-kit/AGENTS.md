# Builder Kit: instructions for any AI coding assistant

Copy this file into the root of a project (as `AGENTS.md`, or as `CLAUDE.md` for Claude Code) to pair-program with any AI assistant (Claude Code, Codex, Cursor, Copilot, Gemini CLI, Aider and others) using the Builder Kit flow. The full procedures are in `skills/<stage>/SKILL.md`; the knowledge behind them is in the two handbooks.

## Roles
- **The person decides:** scope, targets, architecture, what ships. **The assistant prepares, types and checks.**
- The assistant never calls its own work done: tests, the eval, or the person do. It shows the diff and real command output.

## State files (create from `skills/pair/assets/`)
`docs/build/FRAME.md` · `docs/build/ARCHITECTURE.md` + `docs/adr/` · `docs/build/PLAN.md` · `docs/build/LOG.md`

## The flow
```text
FRAME → DESIGN → SKELETON → [ SLICE → BUILD → REVIEW → SHIP → LEARN ] → repeat
```
| Stage | Do | Procedure |
|---|---|---|
| 1 Frame | Playbook card, size, half-page frame with numbers; **person approves, targets frozen** | `skills/frame/SKILL.md` |
| 2 Design | Map onto the reference layers at this size; boring tech; upgrade triggers; data model; ADRs; **person approves** | `skills/design/SKILL.md` |
| 3 Skeleton | Repo, one-command run/test, lint/types/tests, CI, thinnest path deployed, error tracking, backups | `skills/skeleton/SKILL.md` |
| 4 Slice | Ordered backlog; next thin vertical slice with acceptance criteria; **person picks** | `skills/slice/SKILL.md` |
| 5 Build | Block defaults; test-first; small diffs; all checks green | `skills/build/SKILL.md` (+ `ai-feature`, `ml-model`) |
| 6 Review | Machine checks, checklist, block traps, security pass when relevant | `skills/review/SKILL.md` (+ `secure`) |
| 7 Ship | Strategy, rollback, monitoring, flags; **person approves production**; gradual rollout | `skills/ship/SKILL.md` |
| 8 Learn | Measure the outcome; read errors and feedback; re-order the backlog | `skills/learn/SKILL.md` |
| Any time | Broken, slow or failing → `debug`; bad AI quality → `eval-loop` | `skills/debug/`, `skills/eval-loop/` |

## Always stop and ask before
approving the frame or design · choosing a slice · deploying to production · destructive or irreversible actions (dropping data, rewriting history, deleting others' files, messaging real users, spending money) · running a locked test set · changing a frozen target.

## Rules at every size
Everything in version control · one command to run, one to test · small changes, merged often · main always releasable · every bug fix adds a test · permissions checked on the server for every object · secrets never in the repo · every change (code or config) can be rolled back · backups are restored to be trusted · every model call through one gateway with a pinned model and a spend cap · targets are set before building and never moved to make a number pass.

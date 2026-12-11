# Build anything: idea to shipped

*Jasper Nathaniel · the one path every project in this repo follows, whatever the skill*

Nine stages, in order. Each ends in a **gate**: checks that must pass, with the evidence saved, before the next stage starts. A failed gate is a to-do list: fix the biggest cause and re-check. Stopping a project is a separate decision, written down with its reason.

Each skill adds its own checks to these gates in `skills/<skill>/checks.md`. For AI work, read [`skills/ai-engineering/checks.md`](skills/ai-engineering/checks.md) next to this page.

```text
0 IDEA → 1 PROBLEM → 2 FRAME → 3 MEASURE → 4 SKELETON → [ 5 SLICE ↺ ] → 6 VALIDATE → 7 SHIP → 8 LEARN
```

## Size the project first

The gates never change; how much evidence each needs does.

| Size | Example | Problem proof (gate 1) | Measuring stick (gate 3) | Ship (gate 7) |
| --- | --- | --- | --- | --- |
| **S** · a weekend tool for yourself | a script, a bot for your own use | You are the user; write down the pain | 10 acceptance cases | One deploy, rollback known |
| **M** · a tool others use | an internal app, a portfolio product | 5 conversations or 20 real examples | 50 cases, a held-out part locked | Staging, then a few named users |
| **L** · a product people pay for or rely on | anything touching money, health or people's records | 5+ interviews, 3 describe the pain unprompted | 200+ cases, locked test, independent challenge | Flags, canary, monitoring, alerts, rehearsed rollback |

## The stages

### 0 · Idea
- **Do:** write one line: who has the problem, what it costs them, how they cope today.
- **Gate:** the line exists in the skill's idea log (for AI: `intake/register.csv`). Decide on it later, never the same day.

### 1 · Problem is real
- **Do:** talk to the people who have it, or collect real examples of the work being done badly today.
- **Gate (pass all):**
  - [ ] Real examples in hand (count by size, above), not invented ones.
  - [ ] Someone pays for, or works around, this problem today.
  - [ ] If nobody does, stop here and say so in one line.

### 2 · Frame and freeze
- **Do:** write a half-page frame. Template: `skills/<skill>/templates/` (AI: the lean work order, L1–L6).
  1. **Who and what it costs** (with numbers or quotes).
  2. **The bet:** if I build X, user Y will do Z, measured by metric M reaching T.
  3. **Baseline:** the simplest existing way, and its score.
  4. **Kill bar:** the result that means stop or rethink.
  5. **Scope:** what's in, what's out, the parts, and whether code, a model or a person does each step.
  6. **Budget:** time-box, cost per use, response-time limit.
- **Gate:** [ ] the frame is committed and frozen (AI: `python scripts/check_policy.py --freeze WO-...`). Changing the bar later needs a written decision.

### 3 · Build the measuring stick before the thing
- **Do:** write the acceptance cases or test set from the real examples. Split off a held-out part and lock it. Score the baseline on the rest.
- **Gate:**
  - [ ] Cases cover normal use, edge cases and every failure you listed.
  - [ ] Held-out part locked by hash and not opened again until stage 6.
  - [ ] Baseline score recorded.

### 4 · Skeleton
- **Do:** repo, tooling, CI and the thinnest end-to-end path, deployed, before any feature.
- **Gate:**
  - [ ] Lint, tests and policy checks run in CI on every push, and pass.
  - [ ] The empty path runs in a deployed environment (a health check returns OK).
  - [ ] Secrets live in the platform's secret store, never in git.

### 5 · Build in thin slices (repeat)
For each slice, in this order:
1. Pick the next thin slice and write its acceptance criteria.
2. Write the failing test first.
3. Build the simplest thing that makes it pass.
4. Run every check below. Fix inside the slice; never skip one.
5. Review the diff against the self-review checklist (AI: Engineering Manual, Definition of done), then commit with the check results.

- **Gate per slice:**
  - [ ] Lint and type check pass.
  - [ ] Unit tests and one fixture per known failure pass.
  - [ ] Policy checks pass (no secrets, pinned versions, locked sets untouched).
  - [ ] The dev score moved the right way, or the slice is reverted.
- **Gate to leave stage 5:** [ ] on the dev set, the build beats the baseline by the frozen margin, and no guardrail is broken.

### 6 · Validate and challenge
- **Do:** try to prove it doesn't work.
  1. Run the locked held-out set **once**. Re-running until it passes voids the result.
  2. Attack it: bad inputs, abuse, load, security (threat model, injection, permissions).
  3. Ask an independent reviewer (a person, or a fresh AI chat that sees only the frame and the results) to argue it should not ship.
  4. Wait 24 hours, reread, then decide.
- **Gate (ship decision, yours alone):**
  - [ ] The low end of the held-out result's confidence interval clears the baseline.
  - [ ] No open critical finding; cost and latency inside budget.
  - [ ] The decision and its evidence are written down.

### 7 · Ship, end to end
Do these in order. Each line is a check.
1. [ ] **Package:** a container or build artefact, versioned, built by CI from a tagged commit.
2. [ ] **Config:** every setting and model or dependency version pinned in config; secrets in the platform's store.
3. [ ] **Data:** migrations run on staging first; a backup is taken and a restore has been tested.
4. [ ] **Staging:** deploy there; run the smoke test and a short slice of the dev eval against it.
5. [ ] **Observability:** logs, traces, error alerts and a dashboard with the frame's metric, live before launch.
6. [ ] **Safety net:** the feature sits behind a flag; rollback is one command and has been rehearsed once.
7. [ ] **Release gradually:** shadow (runs, nobody sees it) → canary (a few named users) → everyone. Move a step only when the previous one is clean.
8. [ ] **Launch notes:** what shipped, the result ids that justified it, known limits.

### 8 · Operate and learn
- **Do:** watch the first 7 days closely; read a sample of real uses each week; collect feedback.
- **Gate:**
  - [ ] 7 days with no kill alert and a clean review of 20 real uses.
  - [ ] Verdict written: worked, iterate, or stop, with the evidence.
  - [ ] Every lesson turned into a test, a check or a rule, so it is never learned twice.

## Every day
- Start: read yesterday's handoff note; pick one slice.
- Work in two deep blocks; never judge work the same day you built it.
- End: write the handoff note (state, next step, open questions, exact commands to resume).

## Every Friday (60 min)
1. Triage new ideas. 2. Check each active project against its gate and time-box. 3. Read 20 real uses or traces. 4. Compare spend with budget. 5. Pick next week's three priorities.

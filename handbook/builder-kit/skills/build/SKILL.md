---
name: build
description: Implement the current slice or feature test-first, in small steps, with the handbook default for each building block (frontend, API, database, auth, jobs, caching, files, search, email, payments, real-time, integrations, config/flags, time/locale, accessibility). Use whenever the user asks to build, implement, code or add a feature, a slice from the plan, or a function ("build it", "implement the plan", "add X").
---

# Build: one slice, test-first, small diffs

**Output:** working code for the current slice, with tests, all checks green, and the diff shown to the person.

## Steps
1. Read the current slice in `docs/build/PLAN.md`. No slice → run `slice` first.
2. **Look up the block defaults** for every block the slice touches in `references/se-03-building-blocks.md` (Default / If…then / Measure / Traps). Say which default you're using and any "if" that applies. AI parts: `references/ai-03-ai-blocks.md`, or hand that part to `ai-feature`. Trained models: `ml-model`.
3. **Plan the change in 3–7 steps** and show it (files, functions, migrations, tests). Ask only if something is genuinely the person's decision.
4. **For each step:**
   1. write or update the failing test for the behaviour (test-first for logic and bug fixes);
   2. write the smallest code that passes;
   3. run the tests and the linters; show the real output;
   4. tidy (rename, extract) with tests green.
5. **Respect the rules** in `se-04` and `se-02`: business logic free of web/DB/vendor code; timeouts and bounded retries on every network call; idempotent writes for anything retried; migrations expand-then-contract; permission checks on the server for every object; no secrets in code; inputs validated at the boundary.
6. **Risky change?** Put it behind a feature flag (`se-03`, Block 13).
7. **Finish:** all tests and checks pass locally; show `git diff --stat` and the key parts of the diff; tick the acceptance criteria you can prove, and say which you can't yet.
8. Hand off to `review`. Log it.

## Rules
- Never mark the slice done yourself; tests and the person's review do.
- Keep the diff reviewable (aim for under ~400 changed lines; split otherwise).
- If a test fails for a reason you don't understand, stop and use `debug`; don't weaken the test.
- Ask before destructive actions: dropping data, rewriting history, deleting files you didn't create.

## References
`references/se-03-building-blocks.md`, `references/se-04-code-and-testing.md`, `references/se-02-architecture.md`, `references/ai-03-ai-blocks.md`.

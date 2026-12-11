---
name: slice
description: Plan the next thin vertical slice of work - keep an ordered backlog, propose the next slice with acceptance criteria and tests, and get the person's choice. Use when starting the next piece of work, when asked "what should we do next", "break this down", or "plan the feature".
---

# Slice: the next small piece of real value

**Output:** `docs/build/PLAN.md` with the current slice, its acceptance criteria and the tests to add; the person has chosen it.

## Steps
1. Read `FRAME.md`, `ARCHITECTURE.md`, `PLAN.md`, `LOG.md`, and recent feedback or errors.
2. **Keep the backlog ordered:** riskiest unknowns first, then highest value, then nice-to-haves. The playbook card's "hard part" belongs near the top (`references/se-07-playbooks.md`, `references/ai-10-playbooks.md`).
3. **Propose 2–3 candidate slices**, each a thin piece of user value through every layer (not "all the tables first"). For each: value, risk, rough size as a range.
4. **Recommend one.** Stop and let the person pick.
5. **Write the chosen slice:** acceptance criteria as checkable bullets; the tests that prove them; what's explicitly out; flags needed if risky; which blocks it touches (`se-03`, `ai-03`).
6. **Too big?** If it can't be built and reviewed in about a day or two, split it. Unknowns get a time-boxed spike first.
7. Log it.

## Rules
- Fix time, vary scope (*Shape Up*). When a date is fixed, cut scope early and say so; never cut tests.
- Estimates are ranges with a confidence, not promises.

## References
`references/se-08-planning-teams-product.md`, `references/se-07-playbooks.md`, `references/ai-10-playbooks.md`.

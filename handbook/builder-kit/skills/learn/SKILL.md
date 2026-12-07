---
name: learn
description: Close the loop after shipping - measure the outcome number against the frame's target, read errors and user feedback, record learnings, and re-order the backlog. Use after a release, at the end of a cycle, or when asked "did it work", "what did we learn", or "weekly review".
---

# Learn: did it move the number?

**Output:** a dated entry in `docs/build/LOG.md` (measured, learned, next) and an updated, re-ordered `PLAN.md`.

## Steps
1. **Measure** the outcome number and the guardrails from `FRAME.md`, the same way as last time. Say n and the time window; small numbers are noisy.
2. **Read, don't skim:** new errors, slow requests, support messages, user feedback, and (AI) a sample of real traces. Group what you find and count each group.
3. **Compare** with the target. Moving → keep going. Flat → ask whether the slice reached users, whether the metric is right, or whether the assumption was wrong.
4. **Update the backlog:** the biggest failure group or the riskiest open assumption goes to the top.
5. **Delivery health** (`references/se-05-delivery-and-operations.md`, "DORA four keys"): roughly how often you deploy, lead time, change failure rate, time to restore. Improve the worst one.
6. **Record lessons** that would help the next project in the log (what worked, what cost time). Good ones can be added to the handbook's Prince's notes.
7. **Any target change** is a decision for the person, written down with the reason; never quietly moved.
8. Hand back to `pair` → next slice.

## References
`references/se-08-planning-teams-product.md`, `references/se-09-princes-notes.md`, `references/se-05-delivery-and-operations.md`, `references/ai-05-evals-and-iteration.md`.

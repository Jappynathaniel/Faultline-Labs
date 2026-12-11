---
name: ship
description: Ship a reviewed change or launch a product safely - pick the deploy strategy, confirm rollback, monitoring, backups and flags, run the launch checklist, and release gradually. Use when asked to deploy, release, launch, "go live", or "push to production".
---

# Ship: gradually, with a way back

**Output:** the change live for the intended users, with monitoring watched and rollback ready; a log line with what shipped.

## Steps
1. **Preconditions:** the slice is reviewed and CI is green. If not, go back to `review`.
2. **Pick the strategy** from the table in `references/se-05-delivery-and-operations.md` ("Deploying"): rolling, blue-green, canary, flag-gated rollout, expand-and-contract for schema changes, staged rollout for mobile. Config and rule changes ship like code.
3. **Confirm the safety net:**
   - rollback is one command and has worked before;
   - error tracking, logs and the golden signals are visible for this change;
   - backups are current (and a restore has been tested at size M+);
   - risky features are behind a flag;
   - AI changes: model and prompt versions pinned, eval results recorded, spend caps set.
4. **First launch of a product:** run the pre-launch checklist in `references/se-08-planning-teams-product.md` ("Launching") and the size dial in `se-05`; list what's missing and let the person decide.
5. **Stop and get the person's go-ahead** before deploying to production.
6. **Deploy, then watch:** errors, latency, the key business number, for an agreed window. Widen the rollout step by step (staff → a few % → everyone).
7. **Something wrong:** mitigate first (roll back or flag off), diagnose second (`debug`). User-facing incident → blameless postmortem (`se-05`, "Incidents").
8. Log what shipped, when, and what you watched.

## Rules
- Never deploy to production, run migrations that drop data, or message real users without the person's explicit go-ahead.
- Small and often beats big and rare.

## References
`references/se-05-delivery-and-operations.md`, `references/se-08-planning-teams-product.md`, `references/ai-06-data-ops-security.md`.

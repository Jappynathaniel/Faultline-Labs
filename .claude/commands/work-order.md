---
description: OPS-04 · Draft a work order from a promoted intake row (lean by default)
argument-hint: <intake row or problem> [full]
---
Run OPS-04 (Frame and specify) from `handbook/sop.md` for: $ARGUMENTS

1. Confirm the intake row is marked `promoted` in `intake/register.csv`. If not, stop: it has to be promoted in the Friday review first.
2. Choose the template. Use `templates/work-order-full.md` if this is a new Product or if the system scores, ranks or filters people (ENG-11.5 high-risk); otherwise use `templates/work-order-lean.md`. Say which and why.
3. Take the next number: look at `work/` and use `WO-<year>-<next NNN>`. Create `work/WO-YYYY-NNN.md`. Fill in the Type and Flow lines.
4. Fill L1–L3 (or headings 1–9) **only from evidence in the repo**: interview notes in `discovery/`, examples, the intake row. Where evidence is missing, write `TODO: needs evidence (OPS-03)`; do not invent quotes, numbers or baselines.
5. Write the bet as one testable sentence: if we build X, user Y will do Z, measured by M reaching T within D days. Write kill criteria that a result could actually trigger.
6. Link the work order from its intake row.
7. List every TODO left, then stop. Freezing (tag `WO-YYYY-NNN-frozen`) is the accountable person's decision: show the exact command, `git tag WO-YYYY-NNN-frozen && git push origin WO-YYYY-NNN-frozen`, and do not run it.

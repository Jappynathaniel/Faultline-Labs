---
description: OPS-10 · Prepare the Friday review pack (the decisions stay with you)
---
Prepare the OPS-10 weekly review pack from `handbook/sop.md`. Write it to `runs/OPS-10/<date>-weekly/review.md`.

1. **Intake:** list every `pending` row in `intake/register.csv` with its scores and your recommendation (promote, park, reject) and one-line reason. Mark recommendations only; do not change the register.
2. **Work orders:** for each open work order in `work/`, its checkpoint, time-box used versus planned, and whether it is on track. Flag anything that needs extend, cut or kill.
3. **Quality:** list the week's eval runs from `experiments/registry.jsonl` and any incidents in `incidents/`. If production traces are available, note anomalies from a 20-trace sample.
4. **Money (OPS-16):** cash, runway, bookings and pipeline coverage from `finance/` and `sales/pipeline.csv`. Flag runway under 6 months or coverage under 3×.
5. **Pipeline (OPS-14 step 8):** every open deal without a future next-step date, and every deal untouched for 14 days.
6. **Time-boxes:** for any SOP with three or more runs in `runs/index.csv`, the typical actual time against its time-box, and any step skipped three runs in a row (OPS-09 candidates).
7. End with a blank "Decisions" section and "Next week's three priorities" for the accountable person to fill in. Stop.

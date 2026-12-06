---
description: OPS-07 · Run one build task inside its scope contract, through the verification gate
argument-hint: <WO-YYYY-NNN> <task description>
---
Run OPS-07 (Execute a task in the agent workbench) from `handbook/sop.md` for: $ARGUMENTS

1. Open the work order. Confirm checkpoint 2 has passed: freeze file exists, baseline recorded, golden set locked (`evals/golden/<WO-id>/test.lock` exists). If any is missing, stop and say which.
2. Write the scope contract in `runs/OPS-07/<date>-<slug>/scope.md`: the files you may touch, the files you may not, the ENG SOP that governs this task, the checks that define done, and the time-box. Show it and continue only if it is inside the work order's L3 scope.
3. If the task creates a component, write or update its card (`templates/component-card.md`) **before** the code.
4. Do the work. Follow the governing ENG SOP's steps and the Engineering Manual's standards. Log every command you run, with its exit code, in `feedback.log` in the run folder.
5. Run the verification gate: `python scripts/check_policy.py`, the unit tests and fixtures, and the component's dev eval slice (never the locked test set). Save the outputs in the run folder.
6. Report pass or fail with the evidence. You do not mark the task done; a reviewer (a person, or a separate read-only reviewer session) does.
7. Write `handoff.md` in the run folder: state, next step, open questions, exact commands to resume. Append to `runs/index.csv`.

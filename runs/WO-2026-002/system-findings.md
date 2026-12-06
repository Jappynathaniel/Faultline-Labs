# How the Faultline system built WO-2026-002: findings log
Each row records friction between the handbook and real work. These are inputs to OPS-09 (handbook change). Times are wall clock.

| # | Step | Finding | Proposed change |
|---|---|---|---|
| 1 | OPS-04 work order, Flow line | Only two flows are allowed (`Product (Gremlin)`, `Client engagement`). Firm-owned work that isn't hiring-related is forced under the Gremlin brand. Raised by the accountable person. | Rename the flow to `Product (firm-owned)` and/or add an `Internal R&D / platform` flow. Edit `sop.md` C.1, the work-order template and `FLOWS` in `check_policy.py`. |
| 2 | `--lock` CLI | `--lock DIR NAME` takes the *parent* directory. The natural call `--lock .../test test` fails with a confusing "missing" message. | Accept the test directory itself, and print a usage hint on failure. |
| 3 | OPS-04 freeze | Freezing is reserved to the accountable person, but in a fast build the instruction "build it" is the only sign-off available. This cost a deviation note. | Add an explicit "test-run mode" clause: Claude may freeze with a deviation note; the person ratifies at the next checkpoint. |

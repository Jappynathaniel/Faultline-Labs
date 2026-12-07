---
name: debug
description: Find and fix the cause of a bug, failing test, outage, slow page or bad number - reproduce, read the evidence, form one hypothesis at a time, fix with a regression test, and mitigate first in production. Use when something is broken, failing, slow, flaky, or when asked "why is this happening".
---

# Debug: reproduce, narrow, prove, prevent

**Output:** the root cause stated with evidence, a fix with a regression test, and (production) a mitigation and postmortem note.

## Steps
1. **Production is hurting users?** Mitigate first: roll back, turn the flag off, fail over (`references/se-05-delivery-and-operations.md`, "Incidents"). Then diagnose. Ask the person before any production action.
2. **Reproduce** reliably, with the smallest input. Can't reproduce → add logging around the suspected path and gather evidence.
3. **Read the evidence:** the full error and stack trace, logs by request id, recent changes (`git log`, deploys, config, dependency updates).
4. **Check the symptom tables first:**
   - software performance and operations: `se-05` ("Performance") and `se-03` traps (N+1 queries, missing indexes, no timeouts, cache keys);
   - AI quality: `references/ai-05-evals-and-iteration.md` symptom → fix table;
   - ML training and models: `references/ai-09-machine-learning.md` symptom tables;
   - classic incident patterns: `references/se-09-princes-notes.md`.
5. **One hypothesis at a time.** Predict what you'll see if it's true; test it; keep notes. Bisect (`git bisect`, halving the input) when the cause is unclear.
6. **Fix the cause, not the symptom.** Write the failing regression test first, then the fix; run the full suite.
7. **Never** weaken or delete a test to make it pass, or silence an error, without the person agreeing.
8. Log the cause and the fix; for user-facing incidents, draft a blameless postmortem with action items.

## References
`references/se-05-delivery-and-operations.md`, `references/se-03-building-blocks.md`, `references/se-09-princes-notes.md`, `references/ai-05-evals-and-iteration.md`, `references/ai-09-machine-learning.md`.

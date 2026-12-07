---
name: eval-loop
description: Improve AI quality systematically - run the golden set, read the failures, group and count them, fix the biggest in the cheapest place, and re-measure paired. Use when an AI feature's numbers are bad, when asked "why is the AI wrong", "improve accuracy", "evaluate the model/prompt", or before switching models.
---

# Eval loop: run → look → group → fix → measure

**Output:** a paired before/after result and a failure table in `docs/build/LOG.md`; one fix per round.

## Steps
1. **Run** the system on the dev set (or re-score saved outputs if only code around the model changed). Record n, the primary metric, confident-wrong, latency, cost.
2. **Look:** read every failed case end to end (input, retrieved passages, prompt, output, check results). One line per failure: what went wrong.
3. **Group and count** the lines into failure types. Show the table, biggest first.
4. **Fix the biggest type in the cheapest place:** data/parsing → retrieval → code checks → prompt and examples → model choice → fine-tuning. Use the symptom → cause → fix table in `references/ai-05-evals-and-iteration.md`.
5. **Add a test** so the fixed failure stays fixed.
6. **Measure paired** on the same cases. A change is real only if the difference's confidence interval excludes zero; otherwise call it a trend. Watch **both** right answers and confident-wrong: keep a fix that adds wrong answers only if confident-wrong stays within its limit.
7. **Count your trials** and say how many versions you tried.
8. When dev meets every frozen target: propose running the locked test **once**, and stop for the person's go-ahead. Its number is the claim.

## Rules
- Targets never move to make a number pass. The product moves.
- A failed target is a to-do list, not a verdict.
- Never put test-set items in prompts, examples or fixtures.

## References
`references/ai-05-evals-and-iteration.md`, `references/ai-03-ai-blocks.md`, `references/ai-07-princes-notes.md`.

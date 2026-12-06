---
description: OPS-02 · Log a new idea, request, bug or signal in the intake register
argument-hint: <what arrived, in a sentence, plus any link>
---
Run OPS-02 (Intake and triage) from `handbook/sop.md` for: $ARGUMENTS

1. If this is an incident (something live is broken or unsafe), stop: say so and point to ENG-10.6. Do not log it here.
2. Append one row to `intake/register.csv` (never edit existing rows): today's date, source, the problem in one line, the evidence link (or "none yet").
3. Propose exactly one type: Product, Feature, Component, Research or Maintenance. Give the reason in one sentence.
4. Propose 1–5 scores for pain, frequency, evidence of demand, fit with the firm's focus, and effort. Give one line of reasoning per score and mark any score you could not support with evidence as a guess.
5. Leave the decision column as `pending`. The decision (promote, park, reject) is made in the Friday review (OPS-10), never today.
6. Show the new row and stop.

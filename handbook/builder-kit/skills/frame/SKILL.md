---
name: frame
description: Frame a new software, AI or ML project before any code - find its playbook card, pick the size (S to XL), and write a half-page frame with the user, outcome number, targets, risk, scope and appetite. Use when starting a project, when the user has "an idea", or when asked "what should we build first" or "help me scope this".
---

# Frame: decide what to build and how good it must be

**Output:** `docs/build/FRAME.md` (template: the `pair` skill's `assets/FRAME.md`), approved by the person.

## Steps
1. **Find the playbook card.** Ask what they're building, then match it:
   - general software → `references/se-07-playbooks.md` (15 cards);
   - AI or ML product → `references/ai-10-playbooks.md` (13 cards).
   Read the card aloud in short: default stack, the hard part, the number to watch, the week-1 plan, the trap.
2. **Propose a draft frame, don't interview.** In your first reply, write a draft for every heading, using sensible assumptions marked *(assumed)*:
   user and job · today's way and its cost · **one outcome number with a target** · guardrails · quality targets · risk level · **in scope / out of scope for version 1** · appetite.
   Then ask at most 3–5 questions about the assumptions that matter most, and ask the person to correct or approve the draft.
3. **Run the factor map** (`references/se-01-start-here.md`; for AI also `references/ai-01-start-here.md`): one line per factor, "decision" or "n/a". Flag the ones that are unknown.
4. **Challenge, briefly:**
   - Could a spreadsheet, an existing product, a rule or a heuristic do most of it? *(Google Rules of ML #1)*
   - What's the riskiest assumption? How can we test it this week, cheaply?
5. **Pick the size** (S/M/L/XL) with the size dial, and say what that means for tests, review, delivery, security.
6. **AI/ML only:** note the compute tier (`ai-04-compute.md`): run or plan the one-call timing test; plan the golden set (30–50 real cases now, a locked test set if a claim will be made).
7. **Write `FRAME.md`.** Show it. **Stop and ask the person to approve.** After approval, targets are frozen: they change only by an explicit, logged decision.
8. Add a line to `docs/build/LOG.md`.

## Rules
- Targets are numbers, set before building.
- Scope is cut to fit the appetite, not the other way round.
- Don't recommend technology yet; that's `design`.

## References
`references/se-01-start-here.md`, `references/se-07-playbooks.md`, `references/se-08-planning-teams-product.md`, `references/ai-01-start-here.md`, `references/ai-10-playbooks.md`, `references/ai-04-compute.md`.

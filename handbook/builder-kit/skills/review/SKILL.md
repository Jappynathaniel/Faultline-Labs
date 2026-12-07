---
name: review
description: Review code before it merges. Use whenever the user asks to review, check, audit or look over code, a file, a diff, a pull request or a teammate's change ("review this", "can you review it before I merge", "is this ready", "anything wrong with this code"). Runs the checks, reviews against the code-review checklist, the building-block traps and a security pass, and reports findings ranked by severity with fixes.
---

# Review: a second pair of eyes, with a checklist

**Output:** a short review: blocking issues, should-fix, nits, and what's good; checks and tests run with their output.

## Steps
1. **Run the machine checks first:** format, lint, types, tests, secret scan. Report failures; don't review style a formatter decides.
2. **Read the slice's acceptance criteria** (`docs/build/PLAN.md`) and check each is met and proven by a test.
3. **Review the diff** with the checklist in `references/se-04-code-and-testing.md` ("Code quality: what reviewers look for"): design · functionality and edge cases · complexity · tests · naming · comments · consistency · docs.
4. **Check the traps** of each block touched (`references/se-03-building-blocks.md`), e.g. N+1 queries, unbounded lists, missing pagination, permission checks only in the UI, floating-point money, calls without timeouts, non-idempotent retries.
5. **Security pass** if the change touches login, permissions, money, personal data, uploads, external input, or secrets: run the `secure` skill's checklist (`references/se-06-security-and-privacy.md`).
6. **AI changes:** prompt and model versions pinned; outputs schema-checked; checks layer in place; eval run with paired before/after numbers (`references/ai-05-evals-and-iteration.md`).
7. **Report**, most severe first. For each finding: file and line, what's wrong, a concrete failure scenario, the fix.
8. **Decision:** approve when the change **definitely improves overall code health**, even if not perfect (Google's standard). Blocking issues → back to `build`. Log it.

## Rules
- Comment on the code, not the person.
- A finding needs a failure scenario; otherwise it's a nit.
- You can't approve your own unverified work: if you wrote it, say so, and the person makes the call.

## References
`references/se-04-code-and-testing.md`, `references/se-03-building-blocks.md`, `references/se-06-security-and-privacy.md`, `references/ai-05-evals-and-iteration.md`.

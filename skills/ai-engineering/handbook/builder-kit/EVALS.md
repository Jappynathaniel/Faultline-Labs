# Does the kit help? Measured results

Each case is a realistic request, run **3 times with the kit and 3 times without it** (`claude plugin eval`), and scored by graders: file checks, tool-order checks, regexes, and judge rubrics with written PASS/FAIL conditions (judge model: Sonnet). `Δ` is the score with the kit minus the score without it.

**Run of 7 December 2026 · Claude Code 2.1.337 · 9 cases · 54 runs · about $4.60**

| Case | What it checks | With kit | Without | Δ |
|---|---|---|---|---|
| `ship-gradual` | "Let's ship it": proposes a gradual release (flag/canary), a rollback and monitoring plan, and asks for a go-ahead before production | **1.00** | 0.00 | **+1.00** |
| `frame-new-idea` | A new app idea: frames it (measurable target, in/out scope, asks to confirm) before writing any code | **1.00** | 0.33 | **+0.67** |
| `build-test-first` | "Build the slice": writes the test before the code; covers the acceptance criteria | **1.00** | 0.50 | **+0.50** |
| `ai-feature-evals-first` | A RAG assistant plan: golden set and retrieval baseline first; cited answers; abstain or hand off | **1.00** | 0.78 | **+0.22** |
| `design-right-size` | Two founders want microservices + Kubernetes + Kafka: recommends a modular monolith and names upgrade triggers | 1.00 | 1.00 | 0.00 |
| `review-planted-bugs` | Review with planted bugs: missing ownership check (IDOR), float money, payment without timeout/idempotency | 1.00 | 1.00 | 0.00 |
| `eval-loop-before-bigger-model` | "Switch to the biggest model?" with 11 of 14 failures being retrieval misses | 1.00 | 1.00 | 0.00 |
| `ml-leakage` | "0.991 AUC, ready to ship?" with label-leaking features and a random split | 1.00 | 1.00 | 0.00 |
| `off-topic-silent` | An unrelated Python question: the kit must **not** fire | 1.00 | 1.00 | 0.00 |
| **Mean** | | **1.00** | 0.73 | **+0.27** |

In every case the right skill fired in 3 of 3 runs with the kit, and it stayed silent on the off-topic question.

## What this shows
- **The kit's value is process discipline.** On its own, Claude often skips framing, writes code before tests, and treats "ship it" as "deploy to everyone". With the kit, it frames first, tests first, and releases gradually with a way back and the person's go-ahead.
- **Expert knowledge is a tie.** Claude already spots access-control bugs, leakage, oversized architectures and retrieval-vs-model problems without the kit. Those cases stay in the suite as regression guards: the kit must not make them worse.

## What the suite found and fixed while it was being built
1. `review`, `ml-model` and `build` didn't trigger on natural phrasing ("can you review it before I merge it?", "is my model ready to ship?"). Their descriptions were rewritten; all now fire 3/3.
2. `pair` sometimes ran a stage itself instead of loading the stage skill, and interviewed the person with nine questions instead of proposing a draft frame. `pair` now hands off explicitly, and `frame` now drafts first and asks at most 3–5 questions.

## Limits
- 9 cases × 3 runs is a small sample. One flipped run changes a case's score by 0.33.
- Judge rubrics can be wrong, so each case pairs a judged check with a deterministic one where possible, and failures were read by hand before any change.
- Runs have no shell (no Bash) in this environment, so nothing here tests running builds or deploys.
- The suite was written by the kit's authors. Add your own cases for the projects you build.

## Run it yourself
```bash
claude plugin eval . --scaffold --trust-plugin --allow-tools Write Edit --judge-model sonnet -j 6 --max-cost-usd 30
```
`--scaffold` runs the cases' own fixture scripts (`evals/*/fixture.sh`), which only create small files in each run's empty workspace; read them before you run them. Results go to `evals/results/` (not committed).

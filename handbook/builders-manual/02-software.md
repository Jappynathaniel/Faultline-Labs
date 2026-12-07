# Part 2 · Software engineering: the base every product stands on

*This part is the short version. For the full guide, see the [Software Engineering Handbook](../software-handbook/README.md).*

*An AI product is ordinary software with one unreliable part. Most failures are ordinary software failures: no tests, secrets in the repo, no rollback. Get the base right once and reuse it everywhere.*

**Prince's note.** Martin Fowler's "Is High Quality Software Worth the Cost?" answers no trade-off: teams with high internal quality ship *faster*, and the payback comes within weeks, not years. Hamel Husain's Rechat case shows the AI version: hundreds of small code assertions, run on every change, were what let the team improve the AI quickly and safely. **Tests aren't overhead; they're your speed.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Repo / version control (git)** | The project's files with their full history | Every change can be seen and undone |
| **Commit / branch / PR** | A saved change / a parallel line of work / a request to merge a change, with review | Small, reviewed changes break less |
| **Lockfile** | A file that pins the exact version of every dependency | The same code installs the same way everywhere |
| **Environment variable** | A setting given to the program from outside the code | Config and secrets stay out of the repo |
| **Unit / integration / end-to-end test** | Tests one function / several parts together with real storage / the whole system as a user would | Many unit tests, fewer integration, very few end-to-end |
| **Fixture** | A prepared test case, often one per known failure | Proves a bug stays fixed |
| **CI / CD** | Continuous integration: tests run on every push. Continuous delivery: passing code can ship at any time | Problems are caught in minutes |
| **Lint / format / type check** | Automatic checks for mistakes, style and type errors | Free bug-catching |
| **Monolith / microservice** | One deployable program / many small programs talking over a network | **Start with a monolith** |
| **ADR** | Architecture decision record: a short note of one important decision and why | Future-you knows why |
| **SemVer** | Version numbers MAJOR.MINOR.PATCH: MAJOR breaks things, MINOR adds features, PATCH fixes bugs | Users know what an upgrade will do |
| **Idempotent** | Running it twice has the same effect as once | Safe retries |
| **Feature flag / toggle** | An on/off switch for a feature, without redeploying | Ship code dark, release later |
| **Technical debt** | Shortcuts that make later changes slower | Pay it down while it's small |

## The rules that hold at every size
1. **Everything in git.** One command builds or runs; one command runs the tests. *(Joel Test)*
2. **Config and secrets live outside the code,** in environment variables or a secret manager. Commit a `.env.example`, never `.env`. Test: could you make the repo public right now without leaking anything? *(12factor III)*
3. **Pin dependencies** with a lockfile. Every dependency is a long-term cost, so prefer few and well-maintained. *(SWE at Google)*
4. **Anything you care about has a test.** Every bug fix adds a test that would have caught it. *(SWE at Google, the "Beyoncé rule")*
5. **Make it work, make it right, make it fast,** in that order. *(Kent Beck)*
6. **Small changes, merged often.** Small changes are reviewable and easy to undo.
7. **Decisions that are expensive to reverse get an ADR:** the database, a framework, the auth model, a service split.

## Repo layout (default)
```text
project/
  README.md            how to run, test, deploy (the first 5 minutes)
  pyproject.toml       dependencies + lockfile (uv.lock)
  .env.example         every setting the app needs, no real values
  config/              non-secret settings, versioned (model ids, thresholds)
  src/<package>/       the code, split by layer:
     domain/           pure business logic and calculations (no I/O, no model calls)
     llm/              the model gateway (the only code that calls a model)
     retrieval/        index and search
     api/ or cli/      how users reach it
  prompts/             prompt files, versioned name@N
  tests/               unit tests + fixtures (no live model calls; use recorded responses)
  evals/               golden set, eval scripts, replay tools
  runs/                eval run folders (report + per-case results)
  docs/adr/            decision records 0001-title.md
  scripts/             one-off tools
```
**Rule:** `domain/` never imports from `llm/` or `retrieval/`. Logic stays testable without a model.

## Architecture: start small, split only for a reason
- **Default: a modular monolith.** One program with clean internal modules. It's the fastest to build, test and deploy.
- **Split out a service only when something forces it:**
  - a part needs to scale on its own (for example, model serving on a GPU);
  - a different release cadence;
  - a different team;
  - a different security zone.
- **Keep the app stateless:** state lives in a database, cache or queue, reached by a URL in config. *(12factor VI)*
- **Diagram at two levels:** Context (the system and who uses it) and Containers (the deployable parts). Most projects need nothing more. *(C4 model)*
- **Before a big design is final,** check it against six questions *(AWS Well-Architected)*:
  - Can we operate it?
  - Is it secure?
  - Does it recover from failure?
  - Is it fast enough?
  - What does it cost?
  - Does it waste resources?

## Testing
| Kind | Share | What it covers | Speed |
|---|---|---|---|
| **Unit** (small) | Most (about 80%) | Pure functions, schemas, rule tables, calculators, checkers | Milliseconds; every save |
| **Integration** (medium) | Some (about 15%) | Real database, real index, the pipeline with a **recorded** model response | Seconds; every push |
| **End-to-end** (large) | Few (about 5%) | The whole system on real requests | Minutes; before release |
| **Eval** (AI-specific) | Its own suite | Quality on the golden set: dev every change, test once | Part 5 |

The rough 80/15/5 split is the commonly quoted guide, not an exact rule.

- **Test behaviour through public functions,** not internal details.
- **One fixture per known failure mode,** for example "an invented quote is blocked" or "truncated model output becomes an abstention".
- **Unit tests never call a live model.** Use recorded responses, so tests are fast, free and repeatable.
- **Flaky tests** get fixed or deleted the same week.

## Review, CI and release
- **CI on every push:** format → lint → type check → unit tests → policy checks. Keep it under 10 minutes, and fix a red build before anything else. *(Fowler, CI)*
- **Code review:**
  - changes under about 200 lines;
  - review correctness, clarity and tests;
  - leave style to the formatter.
  - Working solo: read your own diff the next morning, and use an AI reviewer (`/code-review`) as the second pair of eyes.
- **Build once, promote the same build** through environments. *(12factor V)*
- **Feature flags** separate "deployed" from "released". Remove release flags within weeks. *(Fowler, Feature Toggles)*
- **Versions:** SemVer for libraries and APIs; commit SHA or date for apps. Version data schemas and prompts too.
- **Track four delivery numbers** when you have users. These are DORA's metrics: use them to reflect, not as targets.
  - how often you deploy;
  - time from commit to production;
  - how often a deploy fails;
  - time to recover.

## Errors and logs
- **Fail fast at startup** on missing or bad config.
- **Validate at every boundary:** user input, file input, model output, tool arguments.
- **Never swallow an exception.** Handle it, or add context and re-raise. Log it once.
- **Timeouts on every network call.** Retries only with idempotency.
- **Users get safe messages; logs get the detail.**
- **Logs:**
  - structured JSON to stdout, carrying a request id;
  - never secrets or personal data. *(12factor XI)*

## Scale dial: software
| Weekend tool | Product with users | Enterprise |
|---|---|---|
| git, README, lockfile, env config, formatter + linter, tests on the core logic, one-command run | + CI on every push, small PRs with review, ADRs, integration tests, structured logs, feature flags, SemVer for APIs | + C4 diagrams, contract tests between services, a dependency update policy, DORA metrics, design reviews against the six questions |

## Costly mistakes
1. Secrets committed to git: they leak forever.
2. Splitting into microservices too early: network failures with no benefit.
3. No tests or CI: every change becomes a gamble, and you slow down.
4. Breaking an API or schema without a version or warning.
5. "We'll clean it up later." Poor internal quality slows every later feature, within weeks. *(Fowler)*

<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 4 · Code, workflow and testing: how changes are made safely

*Good teams aren't the ones that never make mistakes. They're the ones where a mistake is caught in minutes and undone in one step. This part is the daily workflow: the repo, the code, the tests, the review, and the pipeline that checks every change.*

**Prince's note.** Martin Fowler's "Is High Quality Software Worth the Cost?" (2019) shows there is no trade-off: high internal quality makes teams *faster* within weeks, because every new feature is cheaper to add. The DORA research across thousands of teams found the same: speed and stability go together; the best teams deploy more often **and** break less *(Forsgren, Humble, Kim, *Accelerate*, 2018)*. **Tests and small changes aren't overhead; they're your speed.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Version control (git)** | The project's full history of changes | Everything can be seen and undone |
| **Commit / branch / pull request (PR)** | A saved change / a parallel line of work / a request to merge a change, with review | Small, reviewed changes break less |
| **Trunk-based development** | Everyone merges small changes into the main branch at least daily | Avoids painful merges |
| **Lockfile** | A file pinning the exact version of every dependency | Same code installs the same way everywhere |
| **Linter / formatter / type checker** | Tools that catch mistakes, fix style, and check types automatically | Free bug-catching; no style debates |
| **Unit test** | Tests one function or class, fast, no network or database | The bulk of your tests |
| **Integration test** | Tests several parts together with real infrastructure (a real database in a container) | Catches the bugs between parts |
| **End-to-end (E2E) test** | Drives the whole system like a user (a browser) | Few, for the critical paths |
| **Contract test** | Checks that an API still matches what its consumers expect | Lets services change independently |
| **Test double (mock / fake / stub)** | A stand-in for a real dependency in tests | Fast tests; but over-mocking tests nothing |
| **Flaky test** | A test that sometimes passes, sometimes fails, with no code change | Destroys trust in the test suite |
| **Coverage** | The share of code run by tests | A smoke alarm, not a goal |
| **CI / CD** | Continuous integration: every push is built and tested. Continuous delivery: passing code is always deployable | Problems found in minutes |
| **Code review** | Another person reads the change before it merges | Catches defects, spreads knowledge |
| **Refactoring** | Changing code's structure without changing its behaviour | Keeps the code cheap to change |
| **Technical debt** | Shortcuts that make later changes slower | Pay it while it's small |
| **SemVer** | Versions as MAJOR.MINOR.PATCH: breaking / feature / fix | Users know what an upgrade does |

---

## The rules that hold at every size
1. **Everything in version control**: code, config, infrastructure, migrations, docs. One command sets up the project; one command runs the tests *(The Joel Test)*.
2. **Small changes, merged often.** A change a reviewer can read in 10–20 minutes. Big work is split or hidden behind a flag.
3. **The main branch is always releasable.** CI must pass before merge.
4. **Every bug fix adds a test that would have caught it.** "If you liked it, you should have put a test on it" *(Software Engineering at Google, the "Beyoncé rule")*.
5. **Make it work, make it right, make it fast**, in that order *(Kent Beck)*.
6. **Automate the checks a machine can do** (format, lint, types, tests, security scans) so reviewers focus on design and correctness.
7. **Write for the reader.** Code is read far more often than it's written.

## Repo layout (default)
```text
project/
  README.md          what it is; how to run, test and deploy in the first 5 minutes
  .env.example       every setting the app needs, no real values
  docs/adr/          decision records 0001-title.md
  src/ (or app/)     code organised by business area (orders/, billing/, users/)
     <area>/         its models, logic, API handlers, tests nearby or in tests/
     shared/         small, stable utilities only
  tests/             unit, integration, e2e (or alongside the code)
  migrations/        database migrations
  infra/             infrastructure as code
  scripts/           one-off and maintenance tools
  .github/workflows/ CI (or your CI system's folder)
```
**Rule:** business logic doesn't import web, database or external-API code directly; it gets them through small interfaces. Then logic can be tested fast, without infrastructure ("ports and adapters" / hexagonal architecture).

## Choosing a language and framework
- **First choice: what you and your team know well.** Productivity and correctness come from familiarity.
- Otherwise, a mainstream option with a large ecosystem:

| Building | Common strong defaults |
|---|---|
| Web app / API | TypeScript (Next.js, NestJS, Express/Fastify, Hono), Python (Django, FastAPI), Ruby (Rails), Go, Java/Kotlin (Spring), C# (.NET), PHP (Laravel), Elixir (Phoenix) |
| Mobile | Native (Swift/SwiftUI, Kotlin/Jetpack Compose), or cross-platform (React Native/Expo, Flutter) |
| CLI tools | Go, Rust, Python, TypeScript (Node/Bun/Deno) |
| Systems, performance-critical, embedded | Rust, C++, C, Go |
| Data pipelines | Python + SQL |
| Desktop | Web tech (Electron, Tauri), or native |

- **Prefer static types** (TypeScript over JavaScript; type hints + a checker in Python) for anything maintained by more than one person or for more than a few months.

## Code quality: what reviewers look for
*(Google Engineering Practices, "What to look for in a code review")*
1. **Design:** does it belong here? Does it fit the system?
2. **Functionality:** does it do what the author intended, and is that good for users? Edge cases, concurrency.
3. **Complexity:** could it be simpler? Will the next reader understand it quickly?
4. **Tests:** correct, useful tests, that would fail if the code broke.
5. **Naming:** clear names that say what things are and do.
6. **Comments:** explain *why*, not *what*.
7. **Consistency** with the codebase's style (let the formatter decide formatting).
8. **Docs** updated if behaviour or setup changed.

**The standard:** approve a change once it **definitely improves the overall code health**, even if it isn't perfect *(Google Engineering Practices)*. Respond to reviews within one working day. Comment on the code, never the person.

**Working solo:** review your own diff the next morning, and use an automated or AI reviewer as a second pair of eyes.

## Testing strategy

| Layer | How many | Speed | Tests what | Tools (examples) |
|---|---|---|---|---|
| **Static checks** | Everywhere | Seconds | Types, lint, format, secrets | TypeScript/mypy/pyright, ESLint/Ruff, Prettier, gitleaks |
| **Unit** | Many | Milliseconds each | Logic, calculations, rules, edge cases | Jest/Vitest, pytest, JUnit, Go test |
| **Integration** | Some | Seconds | Your code with a real database, queue, cache (in containers) | Testcontainers, docker compose |
| **Contract** | Per API boundary | Seconds | Requests/responses match the agreed schema | Pact, OpenAPI validators |
| **End-to-end** | Few: critical user journeys | Minutes | Sign-up, checkout, the core task | Playwright, Cypress, mobile: Detox/Maestro |
| **Non-functional** | Before launch and on big changes | Varies | Load, security, accessibility | k6/Locust, OWASP ZAP, axe |

*(Fowler, "The Practical Test Pyramid"; Kent C. Dodds's "testing trophy" puts more weight on integration tests for web apps. Both agree: many fast tests, few slow ones.)*

**Good tests:**
- test behaviour through public interfaces, not internal details, so refactoring doesn't break them;
- are deterministic: fixed times (inject a clock), fixed random seeds, no real network;
- name the scenario: `test_refund_rejected_after_30_days`;
- arrange → act → assert, one behaviour per test.

**If…then:**
- **A test is flaky:** quarantine it the same day and fix or delete it. A suite people don't trust is worse than none.
- **Tests are slow:** run unit tests on every save, the full suite in CI, in parallel.
- **Legacy code with no tests:** before changing it, add "characterisation tests" that pin down current behaviour *(Michael Feathers, Working Effectively with Legacy Code)*.
- **Hard-to-get-right logic (parsers, money, permissions):** add property-based tests (Hypothesis, fast-check) that try thousands of generated inputs.

**Coverage:** use it to find untested important code, not as a target. Chasing a number produces tests that assert nothing.

## The CI/CD pipeline (every push)
```text
1. Install from the lockfile (cached)
2. Format check · lint · type check · secret scan
3. Unit tests
4. Build the artefact once (container image or package), tag with the commit id
5. Integration + contract tests against real services in containers
6. Dependency and security scans (SCA, SAST)
7. Deploy the same artefact to staging → smoke tests / e2e on critical paths
8. Deploy to production (automatically, or one click) → watch metrics → auto-rollback on failure
```
- **Build once, deploy the same artefact everywhere.** Configuration changes between environments; the code doesn't.
- **Keep the pipeline under ~10 minutes** to the merge decision. Slow pipelines make people batch changes.
- **Branch protection:** main requires a passing pipeline and a review.

## Dependencies
- Few, popular, actively maintained. Each one is code you're responsible for. On 22 March 2016, the removal of an 11-line npm package (`left-pad`) broke thousands of builds worldwide.
- Lockfiles always; automated update PRs (Dependabot, Renovate) merged weekly while they're small.
- Vulnerability alerts on; fix critical ones within days. Equifax's 2017 breach of about 147 million people came through a web-framework flaw that had a patch available for two months *(US GAO report, 2018)*.

## Versioning and releases
- Applications: version by commit id and date; release notes for users.
- Libraries, APIs and SDKs: **SemVer**; a changelog; deprecate before removing.
- Tag every release in git; be able to rebuild any release.

## Documentation that pays for itself
| Doc | Answers | When |
|---|---|---|
| README | What is it? How do I run, test, deploy it? | Every repo, day one |
| ADRs | Why is it like this? | Every expensive-to-reverse decision |
| Architecture overview (C4 context + containers) | What are the parts and how do they connect? | Size M and up |
| API reference (generated from OpenAPI) | How do I call it? | Any API others use |
| Runbooks | What do I do when X alerts? | Before on-call starts |
| Onboarding guide | How does a new person ship a change on day one? | When the second person joins |

## Technical debt
- Name it: keep a short debt list with the cost of each item ("every new report takes 2 extra days because…").
- Pay it continuously: leave the code a little better than you found it (the "boy scout rule") and reserve a steady share of time (many teams use 10–20%).
- Refactor in small, tested steps. Replace big legacy parts gradually (strangler fig), never with a big-bang rewrite.

## Costly mistakes
1. Long-lived branches and giant PRs.
2. No tests on the code that handles money, permissions or data deletion.
3. Flaky tests tolerated.
4. Different artefacts in staging and production.
5. Dependencies never updated, then updated all at once under pressure.
6. No README: every new person loses days.
7. The big rewrite.

Sources: Forsgren, Humble, Kim, *Accelerate* (2018) and DORA reports; Fowler, "Is High Quality Software Worth the Cost?" and "The Practical Test Pyramid" (Ham Vocke); Google Engineering Practices (google.github.io/eng-practices); *Software Engineering at Google* (2020); Feathers, *Working Effectively with Legacy Code*; Spolsky, "The Joel Test"; SemVer 2.0.0; US GAO, Equifax data breach report (2018).

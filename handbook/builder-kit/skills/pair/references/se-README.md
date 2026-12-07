<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# The Software Engineering Handbook

*One handbook to start and build any software project from scratch, from a weekend tool to an enterprise system: what to decide, in what order, the architecture at every size, the default for every building block, how to test, ship, secure and run it, and the mistakes that cost others millions.*

**Who it's for:**
- **A builder** who wants to make a product end to end and do it properly.
- **A learner** who knows how to code and now wants to know how professional software is designed, built, shipped and run.

Hand it to anyone. It assumes you can program in one language, nothing more. For products with AI or machine learning in them, use it together with the [Builder's Manual](ai-README.md).

**How it's written:**
- Every technical term is explained in plain words where it first appears, in a "Terms used in this part" table at the top of each part. All of them are collected in the [Glossary](se-99-glossary.md).
- Every rule names **where it comes from**: a book, a standard, or a public incident report.
- **"Prince's notes"** are margin notes from real, public software history: what worked, what failed, and what it cost.
- Each building block gives a **default**, **if-then** rules, what to **measure**, and the **traps**. A **size dial** (S → XL) says how much of each practice you need.

## The parts
| Part | What it answers | Read when |
|---|---|---|
| [1 · Start here](se-01-start-here.md) | The 20 factors that decide whether a project works, the first five steps, the size dial | Before every project |
| [2 · Architecture and design](se-02-architecture.md) | The reference map, the stack at each size, upgrade triggers, data design, how parts communicate, decision records | Designing the system |
| [3 · Building blocks](se-03-building-blocks.md) | 15 blocks: frontend, API, database, auth, background jobs, caching, files, search, email, payments, real-time, integrations, config and flags, time and languages, accessibility | Building any feature |
| [4 · Code, workflow and testing](se-04-code-and-testing.md) | Repo layout, language choice, code review, the testing strategy, CI/CD, dependencies, docs, technical debt | Setting up and every working day |
| [5 · Delivery and operations](se-05-delivery-and-operations.md) | Environments, deploys and rollback, infrastructure, observability, SLOs, backups, incidents, performance, cost, DORA metrics | Before users arrive |
| [6 · Security and privacy](se-06-security-and-privacy.md) | OWASP Top 10, the defaults that stop most attacks, threat modelling, supply chain, security testing, privacy law, compliance | Designing, and before launch |
| [7 · Playbooks](se-07-playbooks.md) | 15 project types: SaaS, internal tool, public API, mobile, e-commerce, marketplace, real-time, content site, CLI, library, desktop, browser extension, data pipeline, embedded/IoT, game | **First**, to find where your project starts |
| [8 · Planning, teams and product](se-08-planning-teams-product.md) | Finding what to build, slicing and estimating, working solo or in teams, product metrics, launching, retiring | Planning and launching |
| [9 · Prince's notes](se-09-princes-notes.md) | 15 public incidents and decisions, the laws engineers quote, techniques worth stealing, where experts disagree and our default, the 15 costliest mistakes, the reading list | Any time. Add to it after each project |
| [Glossary](se-99-glossary.md) | Every term, A–Z | Whenever a word is unclear |

## Find what you need
| Your question | Go to |
|---|---|
| "I have an idea. Where do I start?" | Part 7 (find your card) → Part 1 (frame it) |
| "What should the system look like at my size?" | Part 2 |
| "Which language, framework, database, host?" | Part 1 Step 2; Part 4; Part 2 (choosing a store) |
| "How do I build login / payments / uploads / search / jobs…?" | Part 3 |
| "How should I test this?" | Part 4 |
| "How do I deploy safely and know when it breaks?" | Part 5 |
| "Is it secure? What laws apply?" | Part 6 |
| "How do I plan, estimate, and work with a team?" | Part 8 |
| "What's the default where experts disagree?" | Part 9 |
| "What does this word mean?" | Glossary |

## The whole method on one page
1. **Find your playbook, then frame** the user, their job, the outcome number, the quality targets, the risk, the scope and the appetite. Half a page. *(Parts 7, 1)*
2. **Choose boring technology** you know; write the choice in an ADR. *(Parts 1, 2)*
3. **Walking skeleton:** one screen → one endpoint → one table → tests → CI → deployed, in the first days. *(Parts 1, 4, 5)*
4. **Build the hard part of your shape first**, in thin vertical slices. *(Parts 7, 8)*
5. **Put it in front of a real user** in the first one or two weeks. *(Parts 1, 8)*
6. **The loop:** pick the most valuable small change → build it with tests → review → ship through CI behind a flag if risky → watch the numbers → learn. *(Parts 1, 4, 5)*
7. **Grow the architecture only on evidence:** upgrade a layer when its trigger fires. *(Part 2)*
8. **Launch gradually** with monitoring, backups you've restored, a tested rollback and the security basics for your size. *(Parts 5, 6, 8)*

**Rules that hold at every size:**
- everything in version control; one command to run, one to test;
- small changes, merged and deployed often;
- the main branch is always releasable;
- every bug fix adds a test;
- permissions checked on the server for every object;
- secrets never in the repo;
- every change, code or config, can be rolled back;
- a backup isn't a backup until you've restored it.

## How to use it with an AI coding assistant
This handbook decides **what** to build and **how good** it must be; an assistant such as Claude Code can do much of the typing. For each task, give it:
1. the half-page frame and your playbook card;
2. the block's defaults from Part 3;
3. the test command and the definition of done;
4. the instruction "small change, add tests, run them, show me the diff".

You review the diff, the tests and the running result.

## Learning path (if you're new): six weeks
| Week | Do | Read |
|---|---|---|
| 1 | Pick a small idea from Part 7. Frame it. Set up the repo, formatter, linter, tests and CI. Deploy a "hello world" to a real URL | Parts 1, 4, 7 |
| 2 | Build the walking skeleton: one page, one API endpoint, one Postgres table with a migration, one integration test. Draw the C4 context diagram; write your first ADR | Parts 2, 3 (Blocks 1–3) |
| 3 | Add login with a proven library, per-object permission checks, and a test that one user can't see another's data. Add a background job | Part 3 (Blocks 4–5); Part 6 |
| 4 | Add error tracking, structured logs, an uptime check, automated backups, and **restore one**. Practise a rollback | Part 5 |
| 5 | Threat-model your app with STRIDE (1 hour). Add security headers, rate limits, dependency and secret scanning. Load test at 2× expected use | Parts 5, 6 |
| 6 | Put it in front of 3 real users. Measure activation. Write a pre-mortem and the launch checklist. Ship gradually | Part 8; Part 9 |

At the end you'll have a real, deployed, tested, monitored and secured application, and the habits to build the next one at any size.

## Licence and sources
Summaries of external sources are credited inline and listed in [Part 9](se-09-princes-notes.md#reading-list-the-sources-behind-this-handbook). Incident figures come from the companies' own public reports or official investigations.

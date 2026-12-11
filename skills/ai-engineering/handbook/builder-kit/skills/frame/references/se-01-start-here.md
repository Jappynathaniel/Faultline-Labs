<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 1 · Start here: one way to start any software project

*A to-do app, a payments platform, a mobile game backend, a command-line tool: every software project starts with the same questions and follows the same loop. What changes with size is how much of each practice you need. This part gives you the questions, the first five steps, and the size dial.*

**Prince's note.** John Gall observed that *a complex system that works is invariably found to have evolved from a simple system that worked* (Gall's law, *Systemantics*, 1975). Netscape learned the reverse: it stopped to rewrite its browser from scratch, shipped nothing for about three years, and lost the market *(Joel Spolsky, "Things You Should Never Do, Part I", 2000)*. **Start with the simplest thing that works end to end, put it in front of a real user, and grow it in small, safe steps.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Requirement** | Something the software must do (functional) or a quality it must have (non-functional: speed, uptime, security) | Non-functional requirements decide the architecture |
| **User story** | "As a *who*, I want *what*, so that *why*" | Keeps work tied to a real person's need |
| **Acceptance criteria** | The checkable conditions that mean a story is done | "Done" stops being an opinion |
| **MVP** | Minimum viable product: the smallest version that tests whether people want it | Learn before you over-build |
| **Walking skeleton** | The thinnest version that runs end to end through every part: UI → API → database → deploy | Shows the hard problems in week one |
| **Scope: in / out** | What this version does and explicitly doesn't | Stops scope creep |
| **Appetite** | How much time the problem is worth, decided up front | Fixes time, flexes scope *(Shape Up)* |
| **Non-functional requirements (NFRs)** | Latency, throughput, availability, security, privacy, cost, accessibility | Cheap to set early, expensive to retrofit |
| **Size dial** | How much process the project needs: S, M, L, XL | Same loop, more rigour as stakes grow |
| **Definition of done** | The checklist every change meets: tested, reviewed, documented, deployed | Quality by default |

---

## The factor map: everything that decides whether a software project works

At the start of every project, write one line per factor: the decision, or "not applicable". Each points to the part that covers it.

| # | Factor | The question to answer | Part |
|---|---|---|---|
| 1 | **User and job** | Who exactly, doing what, and what does it cost them today? | 1, 8 |
| 2 | **Outcome** | What number shows it works (sign-ups, tasks completed, time saved, revenue)? | 1, 8 |
| 3 | **Build, buy or skip** | Could an existing product, a spreadsheet or a no-code tool do it? | 1 |
| 4 | **Project type** | Web app, API, mobile, CLI, library, data pipeline, real-time, embedded…? | 7 |
| 5 | **Scale** | Users, requests per second, data size, now and in a year | 2, 5 |
| 6 | **Quality targets (NFRs)** | How fast, how available, how secure, how accessible? | 1, 5, 6 |
| 7 | **Risk level** | What happens when it fails: annoyance, lost money, lost data, harm, legal? | 1, 6 |
| 8 | **Architecture** | One deployable or several? Sync or async? Where does state live? | 2 |
| 9 | **Data** | What do you store, how much, how related, how long, who owns it? | 2, 3 |
| 10 | **Tech stack** | Which language, framework, database, host? (Choose boring) | 2, 4 |
| 11 | **Identity and access** | Who logs in, how, and who may see or change what? | 3, 6 |
| 12 | **Integrations** | Payments, email, maps, other companies' APIs? | 3 |
| 13 | **Testing** | What must never break? How do you know? | 4 |
| 14 | **Delivery** | How does code get from a laptop to users, safely, and back out? | 5 |
| 15 | **Observability** | How will you know it's broken before users tell you? | 5 |
| 16 | **Security and privacy** | Threats, secrets, personal data, laws that apply | 6 |
| 17 | **Cost** | Hosting, services, people time; at today's and 10× scale | 5, 8 |
| 18 | **Team and process** | Who builds, reviews, operates? How is work planned? | 8 |
| 19 | **Docs** | How does a new person run, change and deploy it in a day? | 4, 8 |
| 20 | **Lifecycle** | Who maintains it, for how long, and how is it retired? | 8 |

## The first five steps (every project, any size)

### Step 1 · Frame it (30–60 minutes)
Find your project type in the [playbooks (Part 7)](se-07-playbooks.md) first. Then write half a page:
- **User and job:** "A dog walker with 15 clients needs to see today's walks and mark them done from their phone, so they can bill accurately at month end."
- **Today's way and its cost:** a paper notebook and a spreadsheet; about 2 hours of billing errors a month.
- **Outcome:** "Walkers record 95%+ of walks in the app within 4 weeks; billing takes under 15 minutes."
- **Quality targets:** pages load in under 2.5 s on a phone; no data loss; works on a poor connection.
- **Risk level:** low (no payments in version 1).
- **In scope / out of scope:** in: schedule, mark done, monthly summary. Out: payments, client app, route maps.
- **Appetite:** 4 weeks, one developer.

Check before building:
- Could an existing tool, a spreadsheet or a no-code app do 80% of it? Then use that, or use it as the prototype.
- Is this the riskiest part to learn first? Build that first.

### Step 2 · Pick boring technology (30 minutes)
- Use what you or your team already know well. Every new technology spends an "innovation token"; a team has about three *(Dan McKinley, "Choose Boring Technology", 2015)*.
- Defaults unless you have a reason: **one language you know**, **one well-known web framework**, **Postgres** (or SQLite for single-user/local), a **managed host** (PaaS).
- Write the choice in a one-page decision record (ADR, Part 2).

### Step 3 · Walking skeleton (1–2 days)
- The thinnest version through **every** part: one screen → one API endpoint → one database table → automated tests → CI → deployed to a real URL.
- Every step crude, but connected. Deployment and CI on day one are cheapest; added later, they are painful.

### Step 4 · Put it in front of a user (week 1–2)
- One real user, one real task. Watch them use it without helping. Write down every hesitation.
- The cheapest bug to fix is the feature you didn't build.

### Step 5 · Run the loop
```text
1. PICK     the most valuable small change (from user feedback, bugs, the plan)
2. BUILD    it small, with tests, behind a flag if risky
3. REVIEW   by another person or a careful self-review the next day
4. SHIP     through CI to production; watch the metrics
5. LEARN    did it move the outcome? Read errors and user feedback
   → repeat; keep changes small and frequent
```

## The size dial: same loop, more rigour

| | **S** · weekend / personal tool | **M** · product with real users | **L** · growing product, a team | **XL** · enterprise / regulated |
|---|---|---|---|---|
| Planning | A list in the README | A simple board; weekly priorities | Shaped projects, 2–6 week cycles | Roadmaps, portfolio planning, change control |
| Architecture | One program, SQLite or Postgres | Modular monolith, Postgres, PaaS | + background workers, cache, maybe 2–3 services | Services by team, event streams, multi-region |
| Testing | Tests for the core logic | + integration tests, CI on every push | + end-to-end smoke tests, contract tests | + performance, security and compliance testing |
| Review | Self-review next day | Every change reviewed | Code owners, required checks | + segregation of duties, audit trail |
| Delivery | Deploy by one command | CI/CD, staging, one-click rollback | Canary releases, feature flags | Change windows where required, progressive delivery |
| Operations | Uptime ping, backups | Error tracking, logs, 1–2 SLOs | Dashboards, on-call, postmortems | 24/7 on-call, runbooks, disaster-recovery drills |
| Security | No secrets in git, HTTPS, updates | + auth best practice, dependency alerts, MFA | + threat models, security scanning in CI | + penetration tests, SBOM, compliance (SOC 2, ISO 27001) |
| Docs | README | + ADRs, setup in one command | + architecture overview (C4), runbooks | + formal design reviews, compliance docs |

**Move up a size** when users depend on it for money, data or work; when a second developer joins; or when an outage would cost more than a week of your time.

## Using an AI coding assistant to implement
This handbook decides **what** to build and **how good** it must be; an assistant such as Claude Code can do much of the typing. For each task, give it:
1. the half-page frame and the relevant playbook card;
2. the defaults from the relevant block (Part 3);
3. the test command and the definition of done;
4. the instruction "small change, add tests, run them, show me the diff".

You review the diff, the tests and the running result. You stay accountable for what ships.

Sources: Gall, *Systemantics* (1975); Spolsky, "Things You Should Never Do, Part I" (2000); McKinley, "Choose Boring Technology" (2015); Singer, *Shape Up* (Basecamp, 2019); Cockburn on walking skeletons; Beck, *Extreme Programming Explained*.

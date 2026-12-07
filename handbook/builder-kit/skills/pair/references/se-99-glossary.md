<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Glossary · every term in the handbook, A–Z

*Each term in plain words, and the part where it is used. The same terms are explained at the top of each part.*

| Term | Plain words | Why it matters | Part |
|---|---|---|---|
| **Acceptance criteria** | The checkable conditions that mean a story is done | "Done" stops being an opinion | 1 |
| **ADR** | Architecture decision record: one page on one decision, the options and why | Future people know why | 2 |
| **Appetite** | How much time the problem is worth, decided up front | Fixes time, flexes scope *(Shape Up)* | 1, 8 |
| **Architecture** | The decisions that are expensive to change: structure, data, communication, failure handling | Get these few right; the rest can change | 2 |
| **ASVS** | OWASP's Application Security Verification Standard: a checklist at three levels | A concrete definition of "secure enough" | 6 |
| **Attack surface** | Every way in: endpoints, forms, uploads, dependencies, admin tools | Smaller is safer | 6 |
| **Authentication (AuthN)** | Proving who you are | Login, sessions, tokens | 3 |
| **Authorization (AuthZ)** | Deciding what you may do | Checked on the server, for every object | 3 |
| **Back-pressure** | Slowing producers when consumers can't keep up | Prevents overload cascades | 2 |
| **Backlog** | The ordered list of possible work | Order by value and risk, not by who asked loudest | 8 |
| **Bus factor** | How many people could leave before the project is stuck | Raise it with docs and pairing | 8 |
| **C4 model** | Four zoom levels of diagrams: Context, Containers, Components, Code | A shared picture of the system | 2 |
| **Cache** | A fast copy of data that is slow to compute or fetch | Speed, at the cost of staleness | 2 |
| **CI / CD** | Continuous integration: every push is built and tested. Continuous delivery: passing code is always deployable | Problems found in minutes | 4 |
| **Code review** | Another person reads the change before it merges | Catches defects, spreads knowledge | 4 |
| **Cohort** | Users grouped by when they started | Shows whether retention is improving | 8 |
| **Commit / branch / pull request (PR)** | A saved change / a parallel line of work / a request to merge a change, with review | Small, reviewed changes break less | 4 |
| **Consistency** | Whether every reader sees the latest write | Money and inventory need strong consistency | 2 |
| **Container** | A packaged app with everything it needs to run (Docker) | Runs the same everywhere | 5 |
| **Contract test** | Checks that an API still matches what its consumers expect | Lets services change independently | 4 |
| **Conway's law** | Systems end up shaped like the communication structure of the teams that build them | Split services along team lines, not technical layers | 2 |
| **Core Web Vitals** | Google's user-experience speed metrics: LCP, INP, CLS | Measures what users feel | 3 |
| **Coverage** | The share of code run by tests | A smoke alarm, not a goal | 4 |
| **CRUD** | Create, read, update, delete: the basic operations on records | Most internal tools are CRUD | 7 |
| **Cycle / sprint** | A fixed period of work (1–6 weeks) | A rhythm for planning and review | 8 |
| **Data minimisation** | Collecting only what you need | What you don't hold can't leak | 6 |
| **Defence in depth** | Several independent layers of protection | One failure isn't a breach | 6 |
| **Definition of done** | The checklist every change meets: tested, reviewed, documented, deployed | Quality by default | 1 |
| **Design doc / RFC** | A written proposal reviewed before building | Cheap way to catch big mistakes | 8 |
| **Discovery** | Finding out what users need before building | Cheapest way to avoid building the wrong thing | 8 |
| **DORA metrics** | Deployment frequency, lead time for changes, change failure rate, time to restore service | How good your delivery is | 5 |
| **Encryption in transit / at rest** | Protecting data on the network (TLS) / on disk | Baseline expectation | 6 |
| **End-to-end (E2E) test** | Drives the whole system like a user (a browser) | Few, for the critical paths | 4 |
| **Environment** | A complete running copy of the system: development, staging, production | Test where it matches production | 5 |
| **Error budget** | 100% minus the SLO: the failure you can afford | Budget left → ship. Spent → fix reliability | 5 |
| **Estimate** | A forecast of effort, with uncertainty | A range, not a promise | 8 |
| **ETL / ELT** | Extract, transform, load: moving data from sources to a destination | The core of data pipelines | 7 |
| **Feature flag** | An on/off switch for a feature without redeploying | Ship dark, release gradually, kill fast | 3, 5 |
| **Firmware / OTA update** | Software on a device / updating it over the air | A bad update can brick devices | 7 |
| **Flaky test** | A test that sometimes passes, sometimes fails, with no code change | Destroys trust in the test suite | 4 |
| **Frontend / backend** | What runs in the user's browser or device / what runs on your servers | Never trust the frontend: check everything on the backend | 3 |
| **Game loop** | Read input → update the world → draw, many times a second | Central to games and simulations | 7 |
| **i18n / l10n** | Making software translatable / translating it for a locale | Hard to retrofit | 3 |
| **Idempotency** | Doing it twice has the same effect as once | Makes retries safe | 2 |
| **Incident / postmortem** | An unplanned outage or degradation / a blameless write-up of what happened and what changes | Learn once | 5 |
| **Index** | A database structure that makes lookups fast | Missing indexes are the top cause of slow apps | 3 |
| **Infrastructure as code (IaC)** | Servers, databases and networks described in versioned files (Terraform/OpenTofu, Pulumi, CloudFormation) | Rebuild anything; review infra changes like code | 5 |
| **Injection** | Untrusted input interpreted as code or commands (SQL, shell, HTML) | Classic, still common | 6 |
| **Integration test** | Tests several parts together with real infrastructure (a real database in a container) | Catches the bugs between parts | 4 |
| **Least privilege** | Every person, service and key gets only the access its job needs | Limits the damage of any mistake | 6 |
| **Linter / formatter / type checker** | Tools that catch mistakes, fix style, and check types automatically | Free bug-catching; no style debates | 4 |
| **Lockfile** | A file pinning the exact version of every dependency | Same code installs the same way everywhere | 4 |
| **Log / metric / trace** | A record of one event / a number over time / the path of one request across parts | The three signals | 5 |
| **MFA** | Multi-factor authentication: password + a second proof | Stops most account takeovers | 3 |
| **Microservices** | Many small programs, each deployed separately, talking over a network | Solve team-scaling problems; add network and ops problems | 2 |
| **Migration** | A versioned script that changes the database structure | Every environment gets the same schema | 3 |
| **Module boundary** | A line in the code that other modules may only cross through a defined interface | Lets you split later without a rewrite | 2 |
| **Monolith / modular monolith** | One deployable program / one program with strict internal module boundaries | The default: simple to build, test, deploy | 2 |
| **Multi-tenancy** | Many customers (tenants) share one system, each seeing only their own data | Tenant isolation is the #1 risk | 7 |
| **MVP** | Minimum viable product: the smallest version that tests whether people want it | Learn before you over-build | 1 |
| **N+1 query** | Loading a list, then running one more query per item | 1 page = 101 queries | 3 |
| **Non-functional requirements (NFRs)** | Latency, throughput, availability, security, privacy, cost, accessibility | Cheap to set early, expensive to retrofit | 1 |
| **North-star metric** | The one number that best captures the value users get | Aligns everyone | 8 |
| **OAuth / OIDC** | Standards for "log in with Google/Microsoft" and for delegated access | Don't build your own | 3 |
| **Observability** | Being able to answer "what's wrong and why" from logs, metrics and traces | Fix fast | 5 |
| **Offline-first** | The app works without a connection and syncs later | Mobile and field apps need it | 7 |
| **On-call** | Who responds to alerts, and when | Someone must own the pager | 5 |
| **p50 / p95 / p99** | The time that 50 / 95 / 99 of 100 requests stay under | Averages hide the slow users | 5 |
| **PaaS / serverless** | A platform that runs your code without you managing servers | The default until you outgrow it | 5 |
| **Pagination** | Returning results in pages | Unbounded lists take servers down | 3 |
| **Personal data (PII)** | Information about an identifiable person | Laws apply: GDPR, DPDP, CCPA and others | 6 |
| **Product–market fit** | Enough people want it badly enough to keep using or paying | Before it, speed of learning matters most | 8 |
| **Queue / event** | A list of jobs for workers / a message that something happened | Decouple parts in time | 2 |
| **Refactoring** | Changing code's structure without changing its behaviour | Keeps the code cheap to change | 4 |
| **Requirement** | Something the software must do (functional) or a quality it must have (non-functional: speed, uptime, security) | Non-functional requirements decide the architecture | 1 |
| **REST / endpoint** | An API style using URLs and HTTP methods / one URL + method | The default for APIs | 3 |
| **Retrospective** | A regular team look at what to keep, stop and start | Continuous improvement of the process | 8 |
| **Rollback** | Return to the last good version in one step | Your safety net | 5 |
| **Rolling / blue-green / canary deploy** | Replace servers gradually / switch between two full copies / send a small share of traffic to the new version first | How you avoid betting everything on one change | 5 |
| **RPO / RTO** | How much data you can afford to lose / how long you can be down | Sets your backup and recovery design | 5 |
| **SaaS** | Software as a service: a web product customers subscribe to | The most common business software shape | 7 |
| **SBOM** | Software bill of materials: everything your software contains | Answer "are we affected?" in minutes | 6 |
| **SCA / SAST / DAST** | Scanning dependencies for known flaws / scanning your code / testing the running app | Automated checks in CI | 6 |
| **Scope: in / out** | What this version does and explicitly doesn't | Stops scope creep | 1 |
| **SDK** | Software development kit: a library others use to call your service | Its API is a promise | 7 |
| **Secret** | A password, API key, token or private key | Never in code or logs | 6 |
| **SemVer** | Versions as MAJOR.MINOR.PATCH: breaking / feature / fix | Users know what an upgrade does | 4 |
| **Session / token (JWT)** | Server-side record of a login / a signed, self-contained login proof | Sessions are simpler and easier to revoke | 3 |
| **Shaping** | Defining a piece of work's problem, rough solution, boundaries and risks before committing a team | Fewer surprises mid-build | 8 |
| **Single point of failure** | One part whose failure stops everything | Know yours; remove the costly ones | 2 |
| **Size dial** | How much process the project needs: S, M, L, XL | Same loop, more rigour as stakes grow | 1 |
| **SLI / SLO / SLA** | A measured ratio (good requests ÷ all) / your target for it / a contract promise with penalties | Reliability as a number | 5 |
| **SLSA** | A framework of levels for build and supply-chain integrity | Proves what you ship is what you built | 6 |
| **SSR / CSR / static** | Page built on the server / built in the browser by JavaScript / pre-built files | Affects speed, SEO and complexity | 3 |
| **Stateless / stateful** | Keeps nothing between requests / keeps data in memory or on disk | Stateless servers scale by adding copies | 2 |
| **STRIDE** | A checklist of threat types: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege | Makes threat modelling systematic | 6 |
| **Synchronous / asynchronous** | Caller waits for the answer / caller hands off work and continues | Async absorbs spikes and slow work | 2 |
| **Technical debt** | Shortcuts that make later changes slower | Pay it while it's small | 4 |
| **Test double (mock / fake / stub)** | A stand-in for a real dependency in tests | Fast tests; but over-mocking tests nothing | 4 |
| **Threat model** | A structured look at what could go wrong: what you're protecting, from whom, and how | Find design flaws before coding | 6 |
| **Transaction** | Several changes that all happen or none do | Prevents half-finished updates | 2 |
| **Trunk-based development** | Everyone merges small changes into the main branch at least daily | Avoids painful merges | 4 |
| **Unit test** | Tests one function or class, fast, no network or database | The bulk of your tests | 4 |
| **User story** | "As a *who*, I want *what*, so that *why*" | Keeps work tied to a real person's need | 1 |
| **Version control (git)** | The project's full history of changes | Everything can be seen and undone | 4 |
| **Walking skeleton** | The thinnest version that runs end to end through every part: UI → API → database → deploy | Shows the hard problems in week one | 1 |
| **WCAG** | Web Content Accessibility Guidelines; level AA is the common target | Usable by everyone; often a legal requirement | 3 |
| **Webhook** | A call another system makes to yours when something happens | Verify signatures; handle duplicates | 3 |
| **XSS / CSRF / SSRF** | Running attacker script in a user's browser / tricking a browser into sending a request / tricking your server into calling an internal address | Standard web attacks; frameworks block most if used correctly | 6 |

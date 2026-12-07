<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 9 · The Prince's notes: what the textbooks leave out

*Margin notes from real, public software history: the failures everyone learned from, the laws experienced engineers quote, where experts disagree and the default to pick, and the reading list. Add to this page after every project.*

## Lessons from real, public incidents and decisions

| # | What happened | The lesson | Source |
|---|---|---|---|
| 1 | **Knight Capital, 2012:** a deployment missed one of eight servers; a reused feature flag woke up old, dead trading code. About $440M lost in 45 minutes | Delete dead code; never reuse flags; automate deploys and verify every server; have a kill switch | US SEC order (2013) |
| 2 | **GitLab, 2017:** a production database directory was deleted by mistake; several backup methods turned out not to work; about 6 hours of data lost | Test restores on a schedule; guard destructive commands | GitLab postmortem |
| 3 | **AWS S3, 2017:** a mistyped command removed more servers than intended; a major region's S3 was down for hours | Tools should limit the blast radius of a single command and check inputs | AWS post-event summary |
| 4 | **CrowdStrike, 2024:** a faulty content update sent to all machines at once crashed about 8.5M Windows computers | Roll out config and content like code: staged, canaried, with rollback | CrowdStrike review; Microsoft |
| 5 | **Cloudflare, 2019:** one regular expression in a firewall rule exhausted CPUs worldwide for ~27 minutes | Test performance of rules; stage global config changes; bound regex backtracking | Cloudflare blog |
| 6 | **Facebook, 2021:** a network configuration change disconnected its data centres; services were down for about 6 hours, and the tools to fix it were behind the same outage | Keep out-of-band access; don't let recovery tools depend on what they recover | Facebook engineering blog |
| 7 | **left-pad, 2016:** the removal of an 11-line npm package broke builds worldwide | Lockfiles, mirrors, few dependencies | npm blog |
| 8 | **Log4Shell, 2021:** a critical flaw in a ubiquitous logging library | Know what you ship (SBOM); be able to patch in hours | CISA |
| 9 | **Equifax, 2017:** a known framework flaw unpatched for ~2 months; ~147M people's data exposed | Patch critical vulnerabilities in days; know your assets | US GAO report |
| 10 | **Netscape, late 1990s:** stopped to rewrite the browser from scratch; years without a release | Never do a big-bang rewrite; replace gradually | Spolsky, "Things You Should Never Do" |
| 11 | **Segment, 2018:** 140+ microservices became unmanageable; moving back to one service made the team faster | Monolith first; split only for a real force | Segment, "Goodbye Microservices" |
| 12 | **Prime Video, 2023:** a monitoring system moved from distributed serverless functions to one process; infrastructure cost fell 90% | Fit the architecture to the workload, not to fashion | Prime Video Tech blog |
| 13 | **37signals, 2023:** moved steady workloads off the public cloud; projected savings of ~$7M over five years | Run your own cost numbers; the cloud is a choice, not a law | 37signals / DHH |
| 14 | **Healthcare.gov, 2013:** launched to everyone at once and failed under load; rescued by a small team with monitoring and daily stand-ups | Load test, launch gradually, monitor from day one | US GAO; public reporting |
| 15 | **DORA research, 2014–today:** teams that deploy small changes often also have fewer failures and recover faster | Speed and stability go together | *Accelerate*; dora.dev |

## Laws experienced engineers quote

| Law | Says | Use it |
|---|---|---|
| **Gall's law** | A complex system that works evolved from a simple one that worked | Start simple and end-to-end |
| **Conway's law** | Systems mirror the communication structure of the organisation | Design teams and architecture together |
| **Brooks's law** | Adding people to a late project makes it later | Cut scope instead |
| **Hyrum's law** | With enough users, every observable behaviour of your API will be depended on | Keep public surfaces small; version |
| **Hofstadter's law** | It always takes longer than you expect, even when you account for Hofstadter's law | Estimate ranges; buffer integration |
| **Postel's law (with care)** | Be conservative in what you send, liberal in what you accept | Today: be strict on input you validate; tolerant parsing has caused security bugs |
| **Kernighan's law** | Debugging is twice as hard as writing the code, so if you write it as cleverly as possible, you can't debug it | Write simple code |
| **YAGNI** | You aren't gonna need it | Don't build for imagined requirements |
| **Goodhart's law** | When a measure becomes a target, it ceases to be a good measure | Pair metrics with guardrails; watch coverage-chasing |
| **Lindy effect (for tech choices)** | Technology that has survived long tends to keep surviving | Choose boring technology |

## Techniques worth stealing
1. **Walking skeleton on day one:** deployed, with CI, before any feature.
2. **Expand and contract** for every schema change: add → dual-write → backfill → switch → remove.
3. **Feature flags** to separate deploy from release; delete them after.
4. **Idempotency keys** on every external side effect.
5. **The outbox pattern** to update the database and publish an event reliably.
6. **Characterisation tests** before touching legacy code.
7. **Strangler fig** for replacing old systems piece by piece.
8. **Pre-mortems:** before launch, imagine it failed and list why; fix the top three.
9. **"Two-way door vs one-way door" decisions:** decide reversible things fast, irreversible things carefully *(Amazon shareholder letter, 2015)*.
10. **Write the README and the API example first**, then the code.

## Where the experts disagree, and our default

| Question | One side | Other side | **Our default** |
|---|---|---|---|
| Monolith or microservices | Microservices for independent teams and scaling | Monolith first; microservices cost a lot *(Fowler; Segment)* | Modular monolith; split on a written trigger |
| Test pyramid or trophy | Many unit tests *(Fowler/Cohn)* | Mostly integration tests *(Kent C. Dodds)* | Unit tests for logic, integration for the seams, few e2e for critical journeys |
| TDD always | Write the test first, always *(Kent Beck)* | Test-after is fine if tests are good | Test-first for logic and bug fixes; test-after acceptable for glue code |
| ORMs | Productivity and safety | Hide performance problems | ORM for everyday queries; raw SQL for complex ones; always read the query log |
| SPA or server-rendered | Rich interactivity (React etc.) | Simpler, faster HTML (htmx, Hotwire) | Server-rendered for content and CRUD; SPA for highly interactive apps |
| Cloud or own hardware | Elastic, no ops | Cheaper at steady scale *(37signals)* | Cloud/PaaS until steady, large, predictable load makes the numbers say otherwise |
| Static or dynamic typing | Speed of writing | Safety for teams and long-lived code | Static types for anything shared or long-lived |
| Story points or no estimates | Relative estimates for planning | Count items, fix time, cut scope *(Shape Up, #NoEstimates)* | Appetite + small slices; ranges when a date matters |
| Code coverage targets | A number keeps discipline | A number gets gamed *(Goodhart)* | No hard target; review untested risky code |

## The 15 costliest software mistakes
1. Building before talking to users. *(Fitzpatrick; Cagan)*
2. The big-bang rewrite. *(Spolsky)*
3. Microservices before there's a team-scaling problem. *(Fowler; Segment)*
4. Permission checks only in the UI. *(OWASP A01)*
5. Secrets in git. *(12factor; OWASP)*
6. No tests on money, permissions and data deletion.
7. Changes (code or config) pushed everywhere at once. *(CrowdStrike; Cloudflare)*
8. No rollback, or an untested one.
9. Backups never restored. *(GitLab)*
10. Unpatched dependencies. *(Equifax; Log4Shell)*
11. Dead code and reused flags left in production. *(Knight Capital)*
12. No monitoring until users complain.
13. Big batches: long-lived branches, giant PRs, rare deploys. *(DORA)*
14. Adding people to a late project. *(Brooks)*
15. Exotic technology without a reason. *(McKinley)*

## Reading list: the sources behind this handbook

**Books:**
- Kleppmann, *Designing Data-Intensive Applications*;
- Winters, Manshreck, Wright, *Software Engineering at Google* (free online at abseil.io);
- Beyer et al., *Site Reliability Engineering* and *The Site Reliability Workbook* (free at sre.google);
- Forsgren, Humble, Kim, *Accelerate*;
- Brooks, *The Mythical Man-Month*;
- Hunt and Thomas, *The Pragmatic Programmer*;
- Feathers, *Working Effectively with Legacy Code*;
- Fowler, *Refactoring*;
- Ousterhout, *A Philosophy of Software Design*;
- Shostack, *Threat Modeling*;
- Singer, *Shape Up* (free at basecamp.com/shapeup);
- Fitzpatrick, *The Mom Test*;
- Cagan, *Inspired*.

**Free online references:**
- The Twelve-Factor App (12factor.net);
- Google Engineering Practices: code review (google.github.io/eng-practices);
- martinfowler.com: MonolithFirst, StranglerFigApplication, Feature Toggles, The Practical Test Pyramid, Is High Quality Software Worth the Cost?;
- OWASP Top 10 (2025), ASVS, Cheat Sheet Series;
- NIST SP 800-63B (digital identity);
- web.dev (Core Web Vitals); W3C WCAG 2.2;
- C4 model (c4model.com); ADRs (Nygard, 2011); SemVer (semver.org);
- Command Line Interface Guidelines (clig.dev);
- Dan McKinley, "Choose Boring Technology" (boringtechnology.club);
- Joel Spolsky, "The Joel Test" and "Things You Should Never Do";
- DORA research (dora.dev); SLSA (slsa.dev).

**Incident reports and engineering blogs:** the sources in the table at the top of this page.

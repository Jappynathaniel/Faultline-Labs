<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 5 · Delivery and operations: shipping safely and keeping it running

*Writing the code is half the job. The other half is getting it to users safely, knowing when it breaks, fixing it fast, and keeping costs sane. This part covers environments, deployment, infrastructure, observability, reliability, incidents, performance and cost.*

**Prince's note.** On 19 July 2024, a faulty configuration update to CrowdStrike's security software crashed about 8.5 million Windows computers worldwide, grounding flights and closing hospitals' systems. The update went to every machine at once *(CrowdStrike preliminary post-incident review; Microsoft)*. On 28 February 2017, a mistyped command removed more servers than intended and took down Amazon S3 in its largest region for hours *(AWS post-event summary)*. **Every change, including config, goes out gradually, with a fast way back.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Environment** | A complete running copy of the system: development, staging, production | Test where it matches production |
| **Infrastructure as code (IaC)** | Servers, databases and networks described in versioned files (Terraform/OpenTofu, Pulumi, CloudFormation) | Rebuild anything; review infra changes like code |
| **Container** | A packaged app with everything it needs to run (Docker) | Runs the same everywhere |
| **PaaS / serverless** | A platform that runs your code without you managing servers | The default until you outgrow it |
| **Rolling / blue-green / canary deploy** | Replace servers gradually / switch between two full copies / send a small share of traffic to the new version first | How you avoid betting everything on one change |
| **Rollback** | Return to the last good version in one step | Your safety net |
| **Feature flag** | Turn a feature on or off without deploying | Separate deploy from release |
| **Observability** | Being able to answer "what's wrong and why" from logs, metrics and traces | Fix fast |
| **Log / metric / trace** | A record of one event / a number over time / the path of one request across parts | The three signals |
| **SLI / SLO / SLA** | A measured ratio (good requests ÷ all) / your target for it / a contract promise with penalties | Reliability as a number |
| **Error budget** | 100% minus the SLO: the failure you can afford | Budget left → ship. Spent → fix reliability |
| **p50 / p95 / p99** | The time that 50 / 95 / 99 of 100 requests stay under | Averages hide the slow users |
| **RPO / RTO** | How much data you can afford to lose / how long you can be down | Sets your backup and recovery design |
| **Incident / postmortem** | An unplanned outage or degradation / a blameless write-up of what happened and what changes | Learn once |
| **On-call** | Who responds to alerts, and when | Someone must own the pager |
| **DORA metrics** | Deployment frequency, lead time for changes, change failure rate, time to restore service | How good your delivery is |

---

## Environments
- **Local:** one command starts the app and its dependencies (docker compose or a devcontainer).
- **Preview:** a temporary environment per pull request, if your host supports it. Great for review.
- **Staging:** as close to production as possible (same database type and version, same config shape, fake data).
- **Production.**
- Keep them alike *(12factor X, dev/prod parity)*. Never copy real personal data into lower environments without masking.

## Deploying
| Risk of the change | Strategy |
|---|---|
| Low, easily reversible | Rolling deploy |
| Needs instant rollback | Blue-green |
| Risky or high-traffic | **Canary**: 1–5% of traffic → watch errors and latency → widen |
| A new feature | Deploy dark behind a flag → staff → a % of users → everyone |
| Database change | Expand and contract: backward-compatible migrations first, code next, clean-up last |
| Mobile app | Staged rollout in the app stores; server-side flags; force-upgrade path for broken versions |
| Config or rules pushed to many machines | **Same as code:** staged, canaried, with rollback (the CrowdStrike lesson) |

- **One-command rollback, always.** Test it.
- Deploy small and often. The DORA research links frequent, small deploys to lower failure rates and faster recovery *(Accelerate)*.
- Automate deploys from CI; no hand-run steps on servers.

## Infrastructure
- **S–M:** a PaaS. You get deploys, TLS, logs, scaling and managed databases without running servers.
- **L:** managed containers (Cloud Run, ECS/Fargate, Azure Container Apps) and managed databases, all defined in IaC.
- **XL:** Kubernetes or equivalent, run by a platform team; multi-account/project setup; policy as code.
- **Always:** infrastructure in code and reviewed; least-privilege access; separate production credentials; budget alerts on day one.

## Observability
**Minimum from day one:**
- **Error tracking** with stack traces and release tags (Sentry or similar).
- **Structured logs** (JSON) with a request id on every line; no secrets or personal data in logs.
- **Uptime check** from outside on the critical path (not just `/health`).
- **The four golden signals** per service: latency (p50/p95/p99), traffic, errors, saturation (CPU, memory, connections, queue depth) *(Google SRE book)*.

**Size L and up:** distributed tracing (OpenTelemetry), dashboards per service, business metrics next to technical ones (sign-ups, orders, payments).

**Alerting rules:**
- Alert on **symptoms users feel** (error rate, latency, failed checkouts), not on every cause.
- Every alert must be urgent, actionable and need a human. Everything else is a dashboard or a ticket.
- Each alert links to a runbook.

## Reliability targets (SLOs)
- Pick 1–3 SLOs users would notice: "99.9% of API requests succeed over 30 days"; "95% of page loads under 2 s".
- **100% is the wrong target.** Each extra nine costs far more and users can't tell *(Google SRE book)*.

| Availability | Downtime allowed per 30 days |
|---|---|
| 99% | ~7.2 hours |
| 99.5% | ~3.6 hours |
| 99.9% | ~43 minutes |
| 99.95% | ~22 minutes |
| 99.99% | ~4.3 minutes |

- **Error budget policy:** while budget remains, ship features; when it's spent, prioritise reliability work.
- Your SLO can't be higher than the product of your critical dependencies' availability.

## Backups and disaster recovery
- Decide **RPO and RTO** per system (e.g. "lose at most 5 minutes of data, back within 1 hour").
- Automated backups with point-in-time recovery for the database; copies in another region or account.
- **Test restores on a schedule.** In January 2017, GitLab accidentally deleted a production database directory and found that several of its backup methods weren't working; about six hours of data was lost *(GitLab postmortem)*. A backup you haven't restored is a hope, not a backup.

## Incidents
1. **Detect:** alerts or users.
2. **Respond:** one incident lead; a shared channel; a public status page for user-facing outages.
3. **Mitigate first, diagnose second:** roll back, turn the flag off, fail over, scale up.
4. **Resolve**, then write a **blameless postmortem** within a week: timeline, impact, causes, what went well, action items with owners and dates *(Google SRE book)*.
5. Track action items to completion. The point is that the same failure doesn't happen twice.

Write a postmortem when users were affected, data was lost, someone had to intervene manually, or monitoring missed it.

## Performance
- **Set budgets before building:** e.g. API p95 < 300 ms, page LCP < 2.5 s, background job finishes within 5 minutes.
- **Measure, don't guess:** profile the slow path. Usual culprits in order: missing database indexes and N+1 queries → calls to slow external services inside requests → too much data sent to the client → heavy computation that belongs in a background job.
- **Load test** before launches and big changes at 2× expected peak, with realistic, varied data (k6, Locust, Gatling). Run steady, ramp, spike and long "soak" tests.
- Optimise the biggest measured cost first. Re-measure after each change.

## Cost
- Tag all resources by project and environment; budget alerts at 50/80/100%.
- Turn off what's idle: preview and staging environments overnight; scale to zero where possible.
- Watch the usual surprises: data transfer out, log volume, idle databases, NAT gateways, forgotten snapshots.
- Unit economics: know your cost per user or per transaction, and how it changes at 10×.
- Cloud isn't always cheapest at steady, large scale: 37signals moved its stable workloads off the public cloud and projected savings of about $7 million over five years *(37signals / DHH, 2023)*. Decide with your own numbers.

## Measuring delivery: the DORA four keys
| Metric | Question | Strong teams *(DORA research)* |
|---|---|---|
| Deployment frequency | How often do we deploy? | On demand, many times a day |
| Lead time for changes | Commit to production? | Less than a day |
| Change failure rate | What share of deploys cause a failure? | Low, and falling |
| Time to restore | How fast do we recover? | Less than an hour |

Track them roughly from day one (your CI and incident log are enough). Improve the worst one.

## The size dial for delivery and operations
| | S | M | L | XL |
|---|---|---|---|---|
| Hosting | PaaS free tier / one VM | PaaS | Managed containers + IaC | Platform team, Kubernetes, multi-region |
| Deploy | One command | CI/CD to staging and prod, rollback | Canary + flags, preview environments | Progressive delivery, automated rollback, change records |
| Observability | Error tracking, uptime ping | + structured logs, golden signals, 1–2 SLOs | + tracing, dashboards, business metrics | + SLOs per service, central observability platform |
| Incidents | Fix it | Postmortem for user-facing outages | On-call rotation, runbooks, status page | 24/7 follow-the-sun, incident command, regulators notified where required |
| Backups / DR | Automated backups | + restore test quarterly | + cross-region copies, RPO/RTO set | + DR drills, multi-region failover |

## Costly mistakes
1. Changes (code or config) pushed to everyone at once.
2. No rollback, or a rollback that's never been tested.
3. Backups never restored.
4. Alert fatigue: hundreds of alerts, the real one missed.
5. Manual production changes nobody recorded.
6. No budget alerts.

Sources: Google SRE book and workbook (sre.google); Forsgren, Humble, Kim, *Accelerate* and DORA State of DevOps reports (dora.dev); The Twelve-Factor App; CrowdStrike preliminary post-incident review (2024); AWS S3 post-event summary (2017); GitLab database incident postmortem (2017); 37signals cloud exit posts (2023); OpenTelemetry docs.

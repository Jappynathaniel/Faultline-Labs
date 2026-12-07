<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 6 · Data, operations and security: what keeps it running

*Three engineering disciplines every product needs, from the first user onward. Each is short here. The minimum at each size is in the scale dial at the end.*

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Pipeline** | A sequence of steps that moves and transforms data | Ingest → clean → index is a pipeline |
| **Partition** | One slice of a table, often one day's data | Re-run one slice, not everything |
| **Backfill** | Re-running a pipeline over past data | How you fix history after a bug |
| **Data contract** | An agreed, versioned description of a dataset: fields, types, freshness | Producers can't silently break consumers |
| **Schema evolution** | Changing a data shape safely over time | Adding a field is safe; renaming one breaks things |
| **Lineage** | What each dataset was built from | Tells you what to rebuild after a bug |
| **OLTP / OLAP** | The app's live database / the analysis database | Keep heavy analysis off the live database |
| **Environment: dev / staging / prod** | Your machine / a copy of production for testing / the real thing | Test where it matches production |
| **Deploy: rolling / blue-green / canary** | Replace servers gradually / switch between two full copies / send a small share of traffic to the new version first | How to ship without betting everything |
| **Rollback** | Going back to the last good version in one step | Your safety net |
| **SLI / SLO / SLA** | A measured ratio (e.g. good requests ÷ all) / your target for it / a contract promise with penalties | Reliability as a number |
| **Error budget** | 100% minus the SLO: how much failure you can afford | Budget left → ship. Budget spent → fix reliability |
| **Golden signals** | Latency, traffic, errors, saturation | The four things to watch on any service |
| **Postmortem** | A blameless write-up after an incident: what happened, why, what changes | The same failure doesn't happen twice |
| **Toil** | Manual, repetitive work a machine could do | Automate it |
| **Least privilege** | Every person, service and model gets only the access its job needs | Limits the damage of any mistake |
| **SBOM** | Software bill of materials: the list of everything your software contains | Enterprise buyers ask for it |

---

## A · Data engineering

**Rules that hold at every size** *(Beauchemin, Functional Data Engineering)*:
1. **Keep raw data unchanged, forever,** or as long as the law allows. Everything downstream can then be rebuilt.
2. **Pipelines are re-runnable.**
   - Each step fully overwrites its output slice. Never "append and hope".
   - Running it twice gives the same result.
   - A backfill is just a re-run over past slices.
3. **Every dataset has a version or hash.** Pin a corpus by SHA-256, so every eval run names exactly which data it used.
4. **Check quality at every stage:**
   - schema;
   - required fields present;
   - keys unique;
   - values in range;
   - row counts as expected;
   - freshness.

   On important data, a failed check **blocks** publishing.
5. **Schema changes:**
   - Adding an optional field is safe.
   - Renaming, changing a type or removing a field is a breaking change. It needs a new version and a warning period.

**Storage by size:**

| Data size | Choose |
|---|---|
| Under about 1 GB | Files (Parquet, JSONL), SQLite or DuckDB |
| Up to about 1 TB | Postgres for the app (+ pgvector for embeddings); DuckDB or Parquet for analysis |
| Terabytes and up | Object storage with Parquet/Iceberg, or a cloud warehouse (BigQuery, Snowflake) |

**For AI projects specifically:**
- Keep a **data register:** for each source, where it came from, its licence, any personal data, and where it's stored. Check every licence: some datasets allow non-commercial use only.
- **Golden sets** are data: version them, and **lock the test part by hash.**
- Index builds are pipelines: re-runnable, versioned by corpus hash, never edited by hand.

## B · Operations (DevOps and SRE)

**Environments:** keep dev, staging and production as alike as possible (same database type, same versions), and define infrastructure as code. *(12factor X)*

**Shipping safely:**
- **Small risk:** rolling deploy.
- **Instant rollback needed:** blue-green.
- **Risky change:** canary. Send 1–5% of traffic to the new version, watch the golden signals, then widen.
- **AI changes:**
  1. **shadow** first: the new version runs silently beside the old one, and you compare;
  2. then canary;
  3. then an A/B test.
- **One-command rollback, always.**
- **Database migrations** must work with both the old and new code: add first, remove later.

**Reliability as a number** *(SRE book)*:
- Pick 1–3 SLOs users would feel. For example: "99% of answers within 30 s over 30 days", or "99.5% of requests succeed".
- **100% is the wrong target.**
- **Error budget:** while budget remains, ship features. When it's spent, work on reliability.

**Monitoring:**
- Watch the **four golden signals**: latency (as percentiles), traffic, errors, saturation (how full: CPU, memory, queue).
- For AI, add:
  - abstention rate;
  - fallback rate;
  - cost per request;
  - checker failure reasons;
  - a weekly quality sample.
- **Alert on what users feel,** not on every cause. Every alert must be urgent and need a person; everything else goes on a dashboard.

**Incidents:**
1. Stop the bleeding with a rollback, a flag off or a fallback.
2. Write a **blameless postmortem** whenever:
   - users were hurt;
   - data was lost;
   - a person had to step in;
   - monitoring missed it.
3. Every postmortem has action items with owners.

**Toil:** if you do it by hand three times, script it.

**Cost:**
- Tag everything, and set budget alerts on day one.
- Scale to zero when idle; delete what's unused.
- Watch the hidden costs: data transfer, log volume, idle GPUs.
- **Hard caps on model spend** per request, per user and per month.

## C · Security and privacy

**The 10 most common web risks** *(OWASP Top 10, 2025)*:
1. broken access control;
2. misconfiguration;
3. software supply chain;
4. cryptographic failures;
5. injection;
6. insecure design;
7. authentication failures;
8. integrity failures;
9. logging and alerting failures;
10. mishandled errors.

**The 10 LLM risks** *(OWASP LLM Top 10, 2025)*:
1. prompt injection;
2. sensitive data disclosure;
3. supply chain;
4. data and model poisoning;
5. improper output handling;
6. excessive agency;
7. system prompt leakage;
8. vector and embedding weaknesses;
9. misinformation;
10. unbounded consumption.

**What to do:**

| Risk | Do this |
|---|---|
| Broken access | Deny by default. Check permission **on the server, for every object,** on every request. In vector search, filter by tenant **before** scoring |
| Secrets | Secret manager or environment variables. A pre-commit secret scanner (gitleaks). Rotate on any doubt, and at least every 90 days |
| Supply chain | Lockfiles, automated dependency alerts (Dependabot, osv-scanner), CI actions pinned by hash. SBOM for enterprise |
| Prompt injection | Retrieved text, web pages and tool results are data, never instructions. Mark them as untrusted in the prompt. Quarantine suspicious pages at ingest |
| Output handling | Treat model output like user input: escape it, and never send it to `eval`, SQL or a shell. Calculations go through a safe parser (Part 3, Block 7) |
| Excessive agency | Write tools need approval. Irreversible actions need a person. Loop limits |
| Data disclosure | Redact personal data before third-party calls and in logs. Keep secrets out of prompts |
| Unbounded consumption | Rate limits, token caps and cost caps |

**Privacy basics:**
- Collect only what you need.
- Know where every copy lives (a data map).
- Delete on schedule.
- Check the law where your users are: GDPR in the EU, DPDP in India, plus sector rules such as health and finance.
- For AI in finance, the RBI FREE-AI framework applies in India.

## Scale dial: data, operations, security
| | Weekend tool | Product with users | Enterprise |
|---|---|---|---|
| **Data** | Keep raw input; a re-runnable script; files or SQLite/DuckDB | + versioned datasets, quality checks, Postgres, a data register | + data contracts checked in CI, lineage tooling, retention and personal-data classification |
| **Operations** | A managed host (PaaS/serverless), an uptime ping, a budget alert, backups | + staging, infrastructure as code, canary with rollback, 1–3 SLOs, dashboards, postmortems | + error-budget policy, on-call and runbooks, multi-zone and tested disaster recovery, cost reviews |
| **Security** | No secrets in git (scanner), HTTPS, permission checks on every object, dependency alerts, an LLM spend cap | + secret manager, per-service least privilege, security scans in CI, MFA, LLM output handling and tool limits | + threat model per design, SBOM and signed builds, audit logs, penetration tests, red-teaming of AI features, compliance controls |

## Costly mistakes
1. Throwing away raw data: you can never rebuild after a bug.
2. Append-only pipelines that double-count on a re-run.
3. Backups never test-restored.
4. Alerts on every cause, which brings alert fatigue and a missed real outage.
5. No permission check on individual objects, so users read each other's data.
6. No cap on model spend.

Sources:
- canonical texts: 12factor.net, Google SRE book, OWASP Top 10 (2025), OWASP Top 10 for LLM Applications (2025), Beauchemin "Functional Data Engineering", AWS Well-Architected;
- AIEFS security-compliance, guardrails-moderation.

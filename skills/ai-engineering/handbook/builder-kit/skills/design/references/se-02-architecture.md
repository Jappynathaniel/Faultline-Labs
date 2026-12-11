<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 2 · Architecture and design: the shape of the system

*Architecture is the set of decisions that are expensive to change later: how the system is split, where data lives, how parts talk, and what happens when something fails. This part gives the reference map, the default at each size, and the signal that tells you to change it.*

**Prince's note.** In 2018, Segment wrote "Goodbye Microservices": after splitting into more than 140 services, the team was drowning in operational overhead and moved back to a single service, which made them faster *(Segment engineering blog)*. In 2023, the Prime Video team moved an audio/video monitoring system from distributed serverless functions to a single process and cut its infrastructure cost by 90% *(Prime Video Tech blog)*. Martin Fowler's advice holds: **build a monolith first**, keep it modular, and split only when a real force pushes you *(Fowler, "MonolithFirst", 2015)*.

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Architecture** | The decisions that are expensive to change: structure, data, communication, failure handling | Get these few right; the rest can change |
| **Monolith / modular monolith** | One deployable program / one program with strict internal module boundaries | The default: simple to build, test, deploy |
| **Microservices** | Many small programs, each deployed separately, talking over a network | Solve team-scaling problems; add network and ops problems |
| **Module boundary** | A line in the code that other modules may only cross through a defined interface | Lets you split later without a rewrite |
| **Synchronous / asynchronous** | Caller waits for the answer / caller hands off work and continues | Async absorbs spikes and slow work |
| **Queue / event** | A list of jobs for workers / a message that something happened | Decouple parts in time |
| **Stateless / stateful** | Keeps nothing between requests / keeps data in memory or on disk | Stateless servers scale by adding copies |
| **Cache** | A fast copy of data that is slow to compute or fetch | Speed, at the cost of staleness |
| **Consistency** | Whether every reader sees the latest write | Money and inventory need strong consistency |
| **Transaction** | Several changes that all happen or none do | Prevents half-finished updates |
| **Idempotency** | Doing it twice has the same effect as once | Makes retries safe |
| **Back-pressure** | Slowing producers when consumers can't keep up | Prevents overload cascades |
| **Single point of failure** | One part whose failure stops everything | Know yours; remove the costly ones |
| **C4 model** | Four zoom levels of diagrams: Context, Containers, Components, Code | A shared picture of the system |
| **ADR** | Architecture decision record: one page on one decision, the options and why | Future people know why |
| **Conway's law** | Systems end up shaped like the communication structure of the teams that build them | Split services along team lines, not technical layers |

---

## The reference map

```text
   USERS ─► L1 CLIENTS          web · mobile · desktop · CLI · other systems (API)
            L2 EDGE             DNS · CDN · TLS · load balancer · rate limits · WAF
            L3 APPLICATION      API / web server (stateless) — modules by business area
            ├── L4 ASYNC WORK   queue · workers · scheduled jobs
            ├── L5 DATA         primary database · cache · file/object storage · search index
            └── L6 INTEGRATIONS payments · email/SMS · identity provider · third-party APIs
   PLANES (through every layer):
   ║ P1 SECURITY      identity · permissions · secrets · input validation · audit     ║
   ║ P2 OBSERVABILITY logs · metrics · traces · errors · uptime                        ║
   ║ P3 DELIVERY      version control · CI/CD · environments · infrastructure as code ║
   ║ P4 QUALITY       tests · review · performance budgets · accessibility            ║
```

### The stack at each size

| Layer | **S** | **M** | **L** | **XL** |
|---|---|---|---|---|
| L1 Clients | One web UI or CLI | Web app (+ mobile if needed) | + public API, SDKs | + many clients, partners |
| L2 Edge | The host's HTTPS | + CDN for static files | + WAF, rate limits, load balancer | + global traffic management, DDoS protection |
| L3 Application | One program | **Modular monolith** | Monolith + 1–3 services split for a reason | Services owned by teams |
| L4 Async | None, or a cron job | Background job queue (often in Postgres or Redis) | Dedicated queue, several worker types | Event streaming (Kafka-class), many consumers |
| L5 Data | SQLite or Postgres | **Postgres** + object storage (S3-compatible) | + cache (Redis), read replicas, search engine | + sharding or distributed SQL, warehouse |
| L6 Integrations | Direct API calls | + retries, timeouts, webhooks verified | + outbox pattern, circuit breakers | + integration platform, contract tests with partners |
| Hosting | Laptop, free tier | PaaS (Render, Fly, Railway, Heroku, Vercel, Cloud Run) | Managed containers or PaaS at scale | Kubernetes or equivalent, infrastructure as code, multi-region |
| **Things to run** | **1–2** | **3–5** | **6–12** | **many, with platform teams** |

### Upgrade triggers

| Add | Only when | Evidence |
|---|---|---|
| A background queue | A request does work that takes over ~1 s, or must retry, or can happen later (emails, reports, imports) | Slow endpoints; failed sends |
| A cache | A measured hot path is slow or expensive and can tolerate stale data | Profiling shows the query/call dominates |
| Read replicas | The database is CPU-bound on reads after query and index tuning | Database metrics |
| A search engine | Postgres full-text can't meet relevance or speed needs | Search quality and latency tests |
| A separate service | A part needs independent scaling, a different language/runtime, a separate team, or strong isolation (security, failure) | The specific force, written in an ADR |
| Event streaming | Many independent consumers of the same events, replay needed, very high volume | Count of consumers; volume |
| Kubernetes | Many services, a team that can run it, and needs a PaaS can't meet | The unmet need |
| Multi-region | An availability or latency target one region can't meet, or data-residency law | SLO math; legal requirement |
| Sharding / distributed DB | One well-tuned primary can't hold the data or writes | Growth curve vs the largest instance |

## Rules that hold at every size
1. **Modular monolith first.** Organise code by business area (orders, billing, users), not by technical layer. Each module owns its tables; others go through its interface. *(Fowler; Shopify's modular monolith)*
2. **Stateless application servers.** Sessions and files go to the database, cache or object storage, so you can run two copies and replace either. *(12factor VI)*
3. **Every network call has a timeout, a bounded retry with exponential backoff and jitter, and a plan for failure.** *(Marc Brooker, AWS Architecture Blog, "Exponential Backoff and Jitter", 2015)*
4. **Make writes idempotent** when they can be retried: use idempotency keys for payments and other external effects *(Stripe API design)*.
5. **One source of truth for each piece of data.** Copies (caches, search indexes) are rebuilt from it.
6. **Design for the failure you can see:** what if the database, the payment provider or the email service is down for 10 minutes?
7. **Decisions that are expensive to reverse get an ADR.**

## Designing the data
- **Start relational.** Most business data is related (users have orders have items). Postgres handles relational, JSON, full-text search and even vectors. *(Kleppmann, Designing Data-Intensive Applications)*
- **Model the nouns and their relationships first.** Draw the tables before the screens.
- **Constraints in the database:** primary keys, foreign keys, NOT NULL, unique, check constraints. The database is the last line of defence against bad data.
- **Money:** store as integer minor units (cents) or a decimal type, never floating point. Store the currency.
- **Time:** store timestamps in UTC with time zone; convert at the edges. Store the user's time zone separately.
- **IDs:** use non-guessable IDs (UUIDv7 or similar) for anything exposed in URLs.
- **Deletes:** decide early between hard delete, soft delete (a `deleted_at` column) and retention rules required by law.
- **Migrations** are versioned code (Part 3, Database).

**Choosing a store:**

| Need | Default |
|---|---|
| Business data, transactions | Postgres (SQLite for single-user, embedded or local-first) |
| Files, images, backups | Object storage (S3-compatible) |
| Cache, rate-limit counters, short-lived data | Redis or a managed equivalent |
| Full-text search beyond Postgres | OpenSearch/Elasticsearch, Meilisearch, Typesense |
| Analytics over large history | A columnar warehouse (BigQuery, Snowflake, ClickHouse) or DuckDB at small scale |
| Very high write volume key–value | DynamoDB/Cassandra-class, only with evidence |

## Communication between parts

| Style | Use when | Watch out |
|---|---|---|
| **Function call inside the monolith** | Default | Keep module boundaries clean |
| **REST/HTTP + JSON** | Public APIs, most service-to-service calls | Timeouts, versioning, pagination |
| **gRPC** | Internal, high-volume, typed service calls | Harder from browsers; needs tooling |
| **GraphQL** | Many client types needing different shapes of the same data | Query cost limits, caching, N+1 queries |
| **Queue (job)** | Work that can happen later or must retry | Idempotent workers, dead-letter queue |
| **Events (pub/sub)** | Several parts react to the same fact | Ordering, duplicates, schema evolution |
| **Webhooks** | Telling another company's system something happened | Sign them; retry; let receivers dedupe |
| **WebSockets / SSE** | Real-time updates to clients | Connection limits, reconnection logic |

**Writing to the database and sending a message reliably:** use the **outbox pattern**. Write the message into an `outbox` table in the same transaction as the data change; a worker publishes it. Otherwise one succeeds and the other fails.

## Documenting the design
- **C4 diagrams:** a Context diagram (the system and who/what it talks to) and a Container diagram (the deployable parts and stores) cover most needs *(Simon Brown, c4model.com)*.
- **ADRs:** in `docs/adr/0001-title.md`: context, options considered, decision, consequences *(Michael Nygard, 2011)*.
- **A design doc** for anything taking more than ~2 weeks: goal, non-goals, design, alternatives, risks, rollout. Reviewed before coding *(Software Engineering at Google)*.

## Design mistakes that cost the most
1. Microservices before there's a team-scaling problem (distributed monolith: all the costs, none of the benefits).
2. No timeouts, unbounded retries: one slow dependency takes everything down.
3. Shared database tables written by several services.
4. Floating-point money; local-time timestamps.
5. Big-bang rewrites instead of gradual replacement *(Fowler, "StranglerFigApplication")*.
6. Designing for a million users on day one; or for one user when 10,000 are signed up for launch.
7. No decision records: the same debate every six months.

Sources: Fowler, "MonolithFirst" and "StranglerFigApplication"; Segment, "Goodbye Microservices" (2018); Prime Video Tech, "Scaling up the Prime Video audio/video monitoring service and reducing costs by 90%" (2023); Kleppmann, *Designing Data-Intensive Applications*; The Twelve-Factor App; Brooker, "Exponential Backoff and Jitter" (2015); Stripe API docs on idempotent requests; Conway (1968); Brown, C4 model; Nygard, "Documenting Architecture Decisions" (2011); *Software Engineering at Google* (2020).

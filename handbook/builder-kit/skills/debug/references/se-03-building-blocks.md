<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 3 · The building blocks

*Almost every software product is assembled from the same 15 blocks. For each: what it is, the default, if-then rules, what to measure, and the traps. Use the default unless an "if" applies to you.*

**Prince's note.** Most production incidents aren't exotic. On 2 July 2019, one badly written regular expression in a firewall rule pushed Cloudflare's CPUs to 100% worldwide for about 27 minutes *(Cloudflare blog, "Details of the Cloudflare outage on July 2, 2019")*. Ordinary blocks (input handling, retries, config, auth) cause most failures. **Get the boring blocks right, and use well-tested defaults instead of inventing your own.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Frontend / backend** | What runs in the user's browser or device / what runs on your servers | Never trust the frontend: check everything on the backend |
| **SSR / CSR / static** | Page built on the server / built in the browser by JavaScript / pre-built files | Affects speed, SEO and complexity |
| **REST / endpoint** | An API style using URLs and HTTP methods / one URL + method | The default for APIs |
| **Pagination** | Returning results in pages | Unbounded lists take servers down |
| **Migration** | A versioned script that changes the database structure | Every environment gets the same schema |
| **Index** | A database structure that makes lookups fast | Missing indexes are the top cause of slow apps |
| **N+1 query** | Loading a list, then running one more query per item | 1 page = 101 queries |
| **Authentication (AuthN)** | Proving who you are | Login, sessions, tokens |
| **Authorization (AuthZ)** | Deciding what you may do | Checked on the server, for every object |
| **Session / token (JWT)** | Server-side record of a login / a signed, self-contained login proof | Sessions are simpler and easier to revoke |
| **OAuth / OIDC** | Standards for "log in with Google/Microsoft" and for delegated access | Don't build your own |
| **MFA** | Multi-factor authentication: password + a second proof | Stops most account takeovers |
| **Webhook** | A call another system makes to yours when something happens | Verify signatures; handle duplicates |
| **Feature flag** | An on/off switch for a feature without redeploying | Ship dark, release gradually, kill fast |
| **i18n / l10n** | Making software translatable / translating it for a locale | Hard to retrofit |
| **WCAG** | Web Content Accessibility Guidelines; level AA is the common target | Usable by everyone; often a legal requirement |
| **Core Web Vitals** | Google's user-experience speed metrics: LCP, INP, CLS | Measures what users feel |

---

## Block 1 · Frontend (the user interface)
**Default:**
- A mainstream framework your team knows (React/Next.js, Vue/Nuxt, Svelte/SvelteKit), or **server-rendered HTML** with light interactivity (htmx, Hotwire, Livewire) for CRUD-heavy apps.
- A component library or design system (e.g. shadcn/ui, MUI) instead of hand-built widgets.
- Forms validated on the client for speed **and** on the server for safety.

**If…then:**
- **Content site, marketing pages, docs:** static generation (Astro, Next static export, Hugo).
- **Mostly forms and tables (internal tools):** server-rendered HTML, or an internal-tool builder.
- **Highly interactive app (editor, dashboard):** a single-page app framework.
- **SEO matters:** server-side rendering or static generation.

**Measure:** Core Web Vitals at the 75th percentile of real users: **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1** *(web.dev)*; JavaScript bundle size; error rate in the browser.

**Traps:** shipping megabytes of JavaScript to show a form; business rules only in the frontend; no loading, empty and error states.

## Block 2 · API design
**Default:**
- REST + JSON. Nouns in URLs (`/orders/123`), HTTP methods for verbs (GET reads, POST creates, PATCH updates, DELETE removes).
- **Consistent errors:** an HTTP status code + a machine-readable code + a human message (RFC 9457 "problem details" is a good format).
- **Pagination on every list** (cursor-based for large or changing data).
- **Validate every input** against a schema; reject unknown fields on writes.
- **Idempotency keys** on POSTs that cause external effects (payments, emails) *(Stripe)*.
- Describe the API in **OpenAPI**; generate docs and clients from it.

**If…then:**
- **Public API used by others:** version it (`/v1/` or a date-based version header as Stripe does), and never break a published version. Deprecate with notice.
- **Many client types needing different data shapes:** consider GraphQL, with query cost limits.
- **High-volume internal calls between services:** gRPC.

**Measure:** p50/p95/p99 latency and error rate per endpoint; breaking changes caught by contract tests.

**Traps:** returning whole database rows (leaks fields); unbounded lists; inconsistent naming; changing behaviour of a published endpoint (Hyrum's law: every observable behaviour will be depended on by somebody).

## Block 3 · Database
**Default:**
- **Postgres**, managed by your host (backups and upgrades included).
- **Migrations** in version control, run automatically on deploy (Alembic, Prisma, Flyway, Rails/Django migrations).
- An ORM or query builder for everyday queries; plain SQL for complex ones.
- **Transactions** around changes that must happen together.
- **Indexes** on foreign keys and on columns you filter or sort by.

**If…then:**
- **A page is slow:** look at the query log first; run `EXPLAIN ANALYZE`; add the missing index or fix the N+1.
- **Changing a big table in production:** make migrations backward compatible: add the new column → write to both → backfill → switch reads → remove the old one later ("expand and contract").
- **Many connections from serverless functions:** use a connection pooler (PgBouncer or the host's).

**Measure:** slow-query log (anything over ~100 ms), connection count, storage growth, **a restore from backup tested at least quarterly**.

**Traps:** no backups, or backups never restored (see GitLab 2017 in Part 9); migrations that lock a large table; floating-point money; storing files in the database.

## Block 4 · Authentication and authorization
**Default:**
- **Don't build login yourself.** Use your framework's proven auth library or a managed service (Auth0, Clerk, Supabase Auth, Firebase Auth, Cognito, Keycloak self-hosted).
- **Server-side sessions** in secure, HttpOnly, SameSite cookies for web apps. Tokens (OAuth 2.0 / OIDC) for APIs and mobile.
- **Passwords**, if you store them: hash with **Argon2id** (or bcrypt for legacy systems) *(OWASP Password Storage Cheat Sheet)*; at least 8 characters, longer when a password is the only factor; **no forced complexity rules or periodic resets**; block known-breached passwords *(NIST SP 800-63B)*.
- **Offer MFA**; require it for admins.
- **Authorization checked on the server, for every object, on every request:** "can *this* user see *this* order?" Deny by default.

**If…then:**
- **Business customers:** add SSO (OIDC/SAML) and SCIM provisioning when they ask.
- **Complex permissions (teams, roles, sharing):** model them explicitly (roles → permissions), or use a policy engine (OPA, Cedar, OpenFGA/Zanzibar-style for sharing).

**Measure:** failed login rate, account takeover reports, MFA adoption; automated tests that user A can't read user B's data.

**Traps:** checking permissions only in the UI; sequential IDs in URLs with no ownership check (the #1 web risk: broken access control, OWASP A01); long-lived tokens that can't be revoked; logging passwords or tokens.

## Block 5 · Background jobs and scheduling
**Default:**
- A job queue for anything slow, retryable or deferrable: emails, imports, exports, image processing, calls to slow APIs.
- Start with a queue backed by what you already run: Postgres-based (e.g. Solid Queue, Oban, pg-boss, Procrastinate) or Redis-based (Sidekiq, BullMQ, Celery/RQ).
- **Jobs are idempotent** (safe to run twice), have a **retry limit with backoff**, and failed jobs go to a **dead-letter queue** you can see and replay.
- Scheduled jobs (cron) are jobs too, with alerts if they don't run.

**If…then:**
- **Jobs run for minutes to days, or wait on humans:** a durable workflow engine (Temporal and similar).
- **Many independent consumers of the same events:** an event stream (Kafka, Redpanda, Kinesis, Pub/Sub).

**Measure:** queue depth, job age, failure rate, dead-letter count.

**Traps:** doing slow work inside the web request; non-idempotent jobs that charge twice on retry; silent cron failures.

## Block 6 · Caching
**Default:** no cache until profiling shows a hot path. Then, in order: HTTP caching headers and a CDN for static and public content → caching computed results in Redis with a time-to-live → in-process caching for tiny, rarely changing data.

**If…then:**
- **Data must never be stale (balances, stock):** don't cache it, or invalidate on write.
- **Many requests miss the cache at once when it expires** (stampede): add jitter to expiry, or let one request refresh while others wait.

**Measure:** hit rate, latency with and without cache, staleness complaints.

**Traps:** caching per-user data under a shared key (one user sees another's data); no expiry; caching to hide a missing index.

## Block 7 · Files and media
**Default:** object storage (S3-compatible). Upload **directly from the client** with short-lived pre-signed URLs; store only the key in the database; serve through a CDN.

**If…then:** images → resize in a background job, or use an image CDN; user uploads → check type and size, and scan for malware if others will download them; private files → short-lived signed URLs.

**Traps:** files on the app server's disk (lost on redeploy, can't scale); public buckets by accident; trusting the file extension.

## Block 8 · Search
**Default:** database queries with indexes for filters; Postgres full-text search for keyword search.
**If…then:** typo tolerance, facets, relevance tuning or large volume → a search engine (Meilisearch, Typesense, OpenSearch/Elasticsearch), kept in sync from the database by a job or events. Meaning-based search → embeddings (see the Builder's Manual).
**Measure:** zero-result rate, click-through on results, search latency.
**Traps:** `LIKE '%term%'` on large tables; the search index treated as the source of truth.

## Block 9 · Email, SMS and notifications
**Default:** a transactional email provider (Postmark, SendGrid, SES, Resend), sent from a background job; SPF, DKIM and DMARC set up on your domain; templates in version control.
**If…then:** marketing email → a separate provider/stream with unsubscribe; push or SMS → a provider (FCM/APNs, Twilio) with user preferences and quiet hours.
**Measure:** delivery, bounce and complaint rates.
**Traps:** sending in the web request; no unsubscribe (illegal in many countries); test environments emailing real customers.

## Block 10 · Payments and billing
**Default:** **never touch card numbers.** Use a payment provider's hosted checkout or elements (Stripe, Adyen, Braintree, Razorpay, Paddle) so card data never reaches your servers; this keeps your PCI DSS scope minimal.
- Treat the provider's **webhooks** as the source of truth for payment state; verify signatures; handle duplicates and out-of-order events.
- Idempotency keys on every charge.
- Subscriptions: use the provider's billing features before building your own.
- Store money as integers in minor units, with currency.

**If…then:** selling digital goods worldwide with tax handling → a merchant of record (Paddle, Lemon Squeezy, or similar) handles VAT/sales tax for you.
**Measure:** payment success rate, failed-payment recovery, disputes, reconciliation differences (should be zero).
**Traps:** trusting the browser's "payment succeeded" redirect; double charges on retry; floating-point money.

## Block 11 · Real-time
**Default:** polling every few seconds is fine at small scale. Then Server-Sent Events (server → client) or WebSockets (two-way), or a managed service (Pusher, Ably, Supabase Realtime).
**If…then:** collaborative editing → CRDT libraries (Yjs, Automerge); chat → a message store plus a real-time channel; presence → a short-lived store (Redis).
**Measure:** delivery latency, connection count, reconnects.
**Traps:** no reconnect logic; holding all state in one server's memory; one connection per tab multiplying load.

## Block 12 · Third-party integrations and webhooks
**Default:** wrap each external API in one module (an "adapter") with timeouts, retries with backoff, and clear errors. Record every call's outcome.
- **Receiving webhooks:** verify the signature; respond 200 quickly; process in a background job; dedupe by event id.
- **Sending webhooks:** sign them; retry with backoff; let customers see delivery logs.

**Traps:** calling external APIs inside database transactions; no timeout; assuming events arrive once and in order.

## Block 13 · Configuration and feature flags
**Default:**
- Settings in environment variables; secrets in a secret manager; non-secret config in versioned files *(12factor III)*.
- **Feature flags** for risky changes: deploy the code switched off, turn it on for staff, then a percentage of users, then everyone. Remove the flag after release.

**Traps:** flags that are never removed; **reusing an old flag for a new purpose** (Knight Capital lost about $440M in 45 minutes partly this way; Part 9); different config between staging and production that hides bugs.

## Block 14 · Time, locale and languages
**Default:** UTC in storage, the user's time zone at display; ISO 8601 in APIs; all user-facing text through a translation layer from day one if you'll ever need a second language; currency and number formatting by locale.
**Traps:** daylight-saving bugs in scheduling; "midnight" jobs in the wrong zone; text concatenation that can't be translated.

## Block 15 · Accessibility
**Default:** aim for **WCAG 2.2 level AA**: semantic HTML (real buttons, labels on inputs, headings in order), full keyboard use, visible focus, text contrast at least 4.5:1, alt text on meaningful images, captions on video.
**Measure:** automated checks in CI (axe), plus a manual keyboard and screen-reader pass on key flows.
**Traps:** `div` buttons; colour as the only signal; accessibility left to the end (it's expensive to retrofit and often a legal requirement, e.g. the European Accessibility Act from June 2025).

Sources: OWASP Top 10 (2025) and Cheat Sheet Series (Password Storage, Authentication, Session Management); NIST SP 800-63B; web.dev Core Web Vitals; W3C WCAG 2.2; RFC 9457; Stripe API documentation; The Twelve-Factor App; Hodgson, "Feature Toggles" (martinfowler.com); Cloudflare outage report (2019); Kleppmann, *DDIA*.

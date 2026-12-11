<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 7 · Playbooks: how to start the 15 most common software projects

*Find your project in the table, then follow its card. Each card gives: what it is, the default stack, what's hard about it, the number to watch, a first-week plan, and the trap that sinks most attempts. The cards assume the method from Part 1; they tell you where to start, not everything to do.*

**Prince's note.** Most software is one of a few shapes. The shape decides the hard part: for a SaaS app it's permissions and billing; for a mobile app, offline use and app-store releases; for a library, never breaking users. **Know the hard part of your shape before you start, and build it first.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **SaaS** | Software as a service: a web product customers subscribe to | The most common business software shape |
| **Multi-tenancy** | Many customers (tenants) share one system, each seeing only their own data | Tenant isolation is the #1 risk |
| **CRUD** | Create, read, update, delete: the basic operations on records | Most internal tools are CRUD |
| **Offline-first** | The app works without a connection and syncs later | Mobile and field apps need it |
| **SDK** | Software development kit: a library others use to call your service | Its API is a promise |
| **ETL / ELT** | Extract, transform, load: moving data from sources to a destination | The core of data pipelines |
| **Firmware / OTA update** | Software on a device / updating it over the air | A bad update can brick devices |
| **Game loop** | Read input → update the world → draw, many times a second | Central to games and simulations |

---

## Pick your card

| You're building… | Card |
|---|---|
| A web product people sign up and pay for | 1 · SaaS web app |
| A tool for your own staff (admin, back office, dashboards) | 2 · Internal tool |
| An API other developers integrate with | 3 · Public API / platform |
| A phone app | 4 · Mobile app |
| A store or checkout | 5 · E-commerce |
| A place where buyers and sellers meet | 6 · Marketplace |
| Chat, live updates, collaboration | 7 · Real-time app |
| A website for content (marketing, docs, blog) | 8 · Content site |
| A command-line tool | 9 · CLI tool |
| A library or SDK others install | 10 · Library / SDK |
| A desktop app | 11 · Desktop app |
| A browser extension | 12 · Browser extension |
| Moving and transforming data | 13 · Data pipeline |
| Software on devices (IoT, embedded) | 14 · Embedded / IoT |
| A game | 15 · Game |

---

### 1 · SaaS web app
- **Default stack:** one full-stack framework (Next.js, Rails, Django, Laravel, Phoenix) + Postgres + a managed auth service or library + Stripe/Paddle billing + a transactional email provider + a PaaS.
- **Hard parts:** **tenant isolation** (every query scoped to the customer's account), roles and permissions, billing states (trials, failed payments, plan changes), onboarding.
- **Watch:** activation (share of sign-ups who complete the core task), retention by weekly cohort, conversion to paid, churn.
- **Week 1:** walking skeleton with sign-up → create one core thing → see it → deployed; tenant id on every table; one test proving tenants can't see each other.
- **Trap:** building settings, teams and admin panels before one user gets value from the core task.

### 2 · Internal tool
- **Default stack:** an internal-tool builder (Retool, Appsmith, Budibase) or a server-rendered CRUD app (Django admin, Rails, Laravel Filament) on top of the existing database or APIs; company SSO.
- **Hard parts:** permissions (who may change what), audit logs (who changed it), safe access to production data.
- **Watch:** time per task before vs after; errors in the process; adoption by the team.
- **Week 1:** sit with the people who do the task; automate the single most painful step.
- **Trap:** over-engineering. A spreadsheet plus one script may be the right answer.

### 3 · Public API / platform
- **Default stack:** your web framework + OpenAPI spec + generated docs + API keys (OAuth for third-party apps) + rate limits + an API gateway at scale.
- **Hard parts:** **never breaking clients**: versioning, deprecation, consistent errors, pagination, idempotency, webhooks, and great docs.
- **Watch:** time to first successful call for a new developer; error rates by client; support questions per endpoint.
- **Week 1:** write the OpenAPI spec and docs first; get one outside developer to call it.
- **Trap:** changing behaviour of a published endpoint (Hyrum's law). Version from day one.

### 4 · Mobile app
- **Default stack:** cross-platform (React Native/Expo or Flutter) unless you need deep platform features or top performance (then native: SwiftUI, Jetpack Compose) + a backend from Card 1 or a backend-as-a-service (Firebase, Supabase).
- **Hard parts:** offline use and sync, app-store review and release delays, old app versions in the wild (you can't force everyone to update), push notifications, device fragmentation.
- **Watch:** crash-free sessions (aim for 99.5%+), app start time, retention at day 1/7/30, store rating.
- **Week 1:** skeleton app on a real device talking to a real backend; crash reporting on; TestFlight/internal testing track set up.
- **Trap:** no way to turn off a broken feature in versions already installed. Use server-side flags and a minimum-supported-version check.

### 5 · E-commerce
- **Default stack:** a hosted platform (Shopify, WooCommerce, BigCommerce) unless your selling is genuinely unusual; headless commerce (platform backend + custom frontend) if you need a custom experience.
- **Hard parts:** payments, tax, inventory accuracy, page speed (slow pages lose sales), fraud, returns.
- **Watch:** conversion rate, cart abandonment, page speed (Core Web Vitals), payment success rate.
- **Week 1:** launch on a hosted platform; sell one product for real.
- **Trap:** building a custom store from scratch when a hosted platform covers 95% of needs.

### 6 · Marketplace
- **Default stack:** Card 1 + split payments (Stripe Connect or similar) + messaging + reviews + search.
- **Hard parts:** the chicken-and-egg problem (buyers need sellers and vice versa), trust and safety (fraud, fake listings, disputes), payouts and compliance (identity checks on sellers).
- **Watch:** liquidity (share of listings that sell / requests that get matched), repeat rate, disputes.
- **Week 1:** match buyers and sellers manually (a form and a spreadsheet) to prove demand before building matching.
- **Trap:** building the full platform before proving that either side shows up.

### 7 · Real-time app (chat, live dashboards, collaboration)
- **Default stack:** Card 1 + WebSockets/SSE via a managed service (Ably, Pusher, Supabase Realtime) or your framework (Phoenix Channels, Socket.IO); CRDTs (Yjs, Automerge) for collaborative editing.
- **Hard parts:** reconnection and missed messages, ordering, presence, scaling connections, conflict resolution.
- **Watch:** message delivery latency (p95), dropped connections, sync conflicts.
- **Week 1:** two browsers seeing each other's updates, surviving a network drop.
- **Trap:** keeping state in one server's memory; it breaks the moment you run two servers.

### 8 · Content site (marketing, docs, blog)
- **Default stack:** a static site generator (Astro, Hugo, Docusaurus for docs, Next static) + a headless CMS if non-developers edit (Sanity, Contentful, Decap) + a CDN host (Netlify, Vercel, Cloudflare Pages).
- **Hard parts:** speed, SEO, editors' workflow, accessibility.
- **Watch:** Core Web Vitals, search traffic, conversion to the next step.
- **Week 1:** publish the first real page on the real domain.
- **Trap:** a heavy single-page app for content that could be static HTML.

### 9 · CLI tool
- **Default stack:** Go or Rust (single binary, fast) or Python/TypeScript (fast to write); an argument-parsing library; config file + environment variables + flags, in that order of precedence.
- **Hard parts:** clear help text, good error messages, predictable exit codes, working in scripts (machine-readable output like `--json`), installation across operating systems.
- **Watch:** installs, issues filed, time to first successful command.
- **Week 1:** the one command that solves the main job, with `--help`, installable with one command.
- **Trap:** interactive prompts that break scripting. Follow the conventions in the *Command Line Interface Guidelines* (clig.dev).

### 10 · Library / SDK
- **Default stack:** the language's standard packaging and test tools; typed public API; SemVer; a changelog; docs with runnable examples; CI testing on every supported version of the language/runtime.
- **Hard parts:** the public API is forever; supporting many versions; few dependencies (yours become your users').
- **Watch:** downloads, issues, time from release to adoption, breaking-change reports.
- **Week 1:** write the README example first; make it work; publish a 0.x version.
- **Trap:** exposing internals that users then depend on. Keep the public surface small.

### 11 · Desktop app
- **Default stack:** Tauri or Electron with web tech (cross-platform, fast to build), or native (SwiftUI on Mac, WinUI/.NET on Windows) for deep OS integration.
- **Hard parts:** code signing and notarisation, auto-updates, installers per OS, file-system access, offline use.
- **Watch:** crash rate, update adoption, install success.
- **Week 1:** a signed build that installs and auto-updates on each target OS.
- **Trap:** leaving signing and auto-update to the end; they take days and block release.

### 12 · Browser extension
- **Default stack:** Manifest V3, TypeScript, a framework such as WXT or Plasmo for cross-browser builds.
- **Hard parts:** store review, minimal permissions (users and reviewers distrust broad ones), changes to browser APIs, content-script conflicts with websites.
- **Watch:** installs, uninstall rate, store rating.
- **Week 1:** the core action working on the top 3 target websites; published as unlisted for testing.
- **Trap:** asking for "read and change all your data on all websites" when you need one site.

### 13 · Data pipeline
- **Default stack:** SQL + Python; a scheduler/orchestrator (cron at S; Dagster, Airflow or Prefect at M+); dbt for transformations in a warehouse; Parquet/DuckDB at small scale.
- **Hard parts:** re-runnable steps (rerunning gives the same result), late and duplicated data, schema changes upstream, data quality.
- **Watch:** freshness (data age), failed runs, quality-check failures, row counts vs expected.
- **Week 1:** one source → one cleaned table → one report, re-runnable for any day, with quality checks.
- **Trap:** append-only steps that double-count on rerun; throwing away raw data *(Beauchemin, "Functional Data Engineering")*.

### 14 · Embedded / IoT
- **Default stack:** the vendor's SDK and a real-time OS (Zephyr, FreeRTOS) or embedded Linux; C/C++ or Rust; MQTT for device-to-cloud messages; a device-management service for fleets.
- **Hard parts:** safe over-the-air updates (with automatic rollback if the new firmware fails), security of devices in the field (unique credentials, signed firmware), power use, unreliable networks, testing on real hardware.
- **Watch:** update success rate, device online rate, crash/reboot rate, battery life.
- **Week 1:** one device sending one reading to the cloud; an OTA update that can roll itself back.
- **Trap:** shared default passwords and unsigned firmware; one bad update bricking a fleet. Update in stages (see CrowdStrike, Part 5).

### 15 · Game
- **Default stack:** a game engine (Godot, Unity, Unreal) rather than your own; for web games, a framework such as Phaser or PixiJS.
- **Hard parts:** finding the fun (needs fast iteration on a playable prototype), performance (frame rate), content production, and, for online games, server authority and cheating.
- **Watch:** playtest feedback, session length, retention, frame rate on minimum-spec hardware.
- **Week 1:** a playable prototype of the core mechanic with placeholder art; 5 people play it.
- **Trap:** building the engine, menus and art before the core mechanic is fun. Original games only: don't clone someone else's game.

---

## What every card has in common
1. **A walking skeleton** through every part, deployed, in the first days.
2. **A real user** using it in the first one or two weeks.
3. **The hard part of the shape built first**, not last.
4. **Tests on what must never break** (money, permissions, data).
5. **CI/CD and rollback** from day one.
6. **One number** that shows it's working, watched weekly.

Sources: Part 1–6 sources; *Command Line Interface Guidelines* (clig.dev); Beauchemin, "Functional Data Engineering"; Chrome Extensions Manifest V3 docs; Apple and Google app-store guidelines.

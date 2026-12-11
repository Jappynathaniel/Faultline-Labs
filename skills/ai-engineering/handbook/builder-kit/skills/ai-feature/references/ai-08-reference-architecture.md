<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 8 · The reference architecture: one map, every size

*Every AI product, from a weekend script to a bank-grade platform, is built from the same eight layers and four "planes" that run through all of them. This part shows the whole map, what each piece is for, what to use at each size, and the exact signal that tells you to upgrade a piece. Build the small version first. Upgrade a layer only when its trigger fires.*

**Prince's note.** Popular "production agentic AI stack" diagrams show 9 layers and 18 tools: Kong, Keycloak, LangGraph, Temporal, LiteLLM, Envoy, Qdrant, Postgres, vLLM, Kubernetes, and more. That is a fair picture of the **end state** of a large enterprise platform. It is the wrong **starting** point. Google found that in real ML systems the model code is a small fraction of the whole; the rest is plumbing *(Sculley et al., "Hidden Technical Debt in Machine Learning Systems", 2015)*. Every tool you add is plumbing you must run, secure and debug. Anthropic's advice is the same: start with the simplest thing, and add complexity only when it measurably improves results *(Building effective agents)*. **Most products need about 5 components, not 18.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Layer** | One job in the request path: receive, decide, fetch context, call a model, act, check | Each layer has one owner and one interface |
| **Plane** | A concern that runs through **every** layer: guardrails, observability, evaluation, cost and config | Drawn as one box, it gets built in one place and missed everywhere else |
| **Request path** | The steps one user request passes through, start to finish | What you trace, time and test |
| **Orchestrator** | The code that decides the steps: a fixed workflow or an agent loop | Where most bugs live |
| **Workflow vs agent** | Workflow: code decides the steps. Agent: the model decides the next step | Workflows are cheaper, faster and testable. Agents only when steps can't be known |
| **Durable execution** | A job whose state is saved after every step, so a crash resumes instead of restarting | Needed for long jobs and human approvals that wait hours |
| **Model gateway** | One module every model call goes through: pinned model, timeout, retries, fallback, cost cap, logging | Swap models, cap spend and see everything in one place |
| **API gateway** | The front door for requests: authentication, rate limits, quotas | Needed once you have several services or outside API customers |
| **Identity (AuthN / AuthZ)** | AuthN: who are you? AuthZ: what may you do? | Every object checked on the server, every request |
| **SSO / OIDC / SAML** | Log in once with your company account / the protocols that make it work | Enterprise buyers require it |
| **Inference server** | Software that runs a model on your own GPUs and serves it as an API (vLLM, SGLang, TGI) | Only when you host your own models |
| **Sandbox** | An isolated place where code or a browser runs, with no access to secrets or the network unless allowed | Model-written code and web pages are untrusted |
| **Circuit breaker** | Code that stops calling a failing service for a while and returns a fallback | Stops one failure turning into a retry storm |
| **Dead-letter queue (DLQ)** | Where failed background jobs go so they aren't lost | Failures you can see and replay |
| **Upgrade trigger** | The measured signal that says a layer has outgrown its simple version | Upgrade on evidence, not on fashion |

---

## The map

```text
                 ┌──────────────────────────────────────────────────────────────┐
   USER  ──────► │ L1  CLIENT          web app · mobile · API · chat · email     │
                 ├──────────────────────────────────────────────────────────────┤
                 │ L2  EDGE            login · permissions · rate limits · quotas│
                 ├──────────────────────────────────────────────────────────────┤
                 │ L3  ORCHESTRATION   workflow (default) or agent · state ·     │
                 │                     step budget · human approval             │
                 ├───────────────┬───────────────┬───────────────┬──────────────┤
                 │ L4  CONTEXT   │ L5  MODEL     │ L6  TOOLS     │ L7  CHECKS   │
                 │ & DATA        │ GATEWAY       │ & ACTIONS     │ (code)       │
                 │ ingest · search│ pin · route · │ read tools ·  │ quotes match │
                 │ database ·     │ fallback ·    │ write tools   │ math by code │
                 │ memory         │ cap · log     │ in a sandbox  │ schema · rules│
                 ├───────────────┴───────┬───────┴───────────────┴──────────────┤
                 │ L8  INFERENCE         API models (default) or your own GPUs  │
                 └──────────────────────────────────────────────────────────────┘
   PLANES (through every layer):
   ║ P1 GUARDRAILS & SECURITY   input · retrieved text · tool calls · output   ║
   ║ P2 OBSERVABILITY           one trace per request: every step, time, cost ║
   ║ P3 EVALUATION & IMPROVEMENT golden set · error analysis · regression gate ║
   ║ P4 COST & CONFIG           versioned prompts/config · spend caps · flags ║
```

**Read it like this:** a request comes in at L1, is checked at L2, and L3 decides the steps. Each step fetches context (L4), calls a model through the gateway (L5), uses a tool (L6), and is checked by code (L7). Models run at L8. The four planes are not boxes in the path: they touch every step.

### What the popular 9-stage diagram gets wrong, and the fix

| Problem | Why it hurts | Fix in this map |
|---|---|---|
| It assumes an agent at the centre | Errors compound with every agent step; agents cost more and are harder to test *(Anthropic; Applied LLMs)* | L3 defaults to a workflow. Agent only when the steps can't be known in advance |
| No **verification** layer | Code checks (quotes match, code does maths, schema, business rules) are the cheapest big quality gain | L7 is its own layer, on every model output |
| Guardrails drawn as one layer | Injection arrives through retrieved pages and tool results, not only the user's input | P1 is a plane: check input, retrieved text, tool calls and output |
| Observability and evals drawn as late stages | Teams add them "later", which means after the first incident | P2 and P3 are planes, built in week one |
| Two or three tools per job (Kong + Envoy + LiteLLM; LangGraph + Temporal) | Each tool is something to run, upgrade and debug | One tool per job until a trigger says otherwise |
| No cost control, no prompt versioning, no ingestion pipeline | Runaway bills; silent prompt changes; bad data in | P4 plane; L4 includes ingestion |
| Self-hosted inference shown as standard | Most products should call an API (Part 4) | L8 defaults to API; self-host on a trigger |

---

## The layers, one by one

Each layer has: what it does, the default at each size, the trigger to upgrade, and the trap.

### L1 · Client
**Does:** shows results, collects input and feedback, streams long answers.
- **S:** a CLI, a notebook, or a simple web page (Streamlit, Gradio, or plain HTML).
- **M–L:** a real web app (Next.js + React, or your team's framework). Stream responses. Show sources and let users flag bad answers with a reason.
- **XL:** several clients (web, mobile, API for customers, integrations into Slack or email) on one backend API.
- **Upgrade when:** outside users arrive (move off notebooks), or customers ask for an API.
- **Trap:** a thumbs-up/down button with no reason. You learn nothing. Ask "what was wrong?" with 3–5 choices *(Jason Liu)*.

### L2 · Edge: identity, permissions, limits
**Does:** who is this, what may they see, how much may they use.
- **S:** an API key or one password; HTTPS; a spend cap at the model provider.
- **M:** a managed auth service (Auth0, Clerk, Supabase Auth, Cognito) or your framework's auth. Permission check **on the server, for every object**. Rate limits in the app.
- **L:** an API gateway when you have several services or external API customers (Kong, a cloud API gateway). Per-tenant quotas.
- **XL:** SSO for enterprise customers (OIDC/SAML, e.g. Keycloak or a managed identity provider), audit logs, per-tenant data isolation.
- **Upgrade when:** a customer requires SSO → add SSO. A second service needs the same auth and limits → API gateway.
- **Trap:** permission checks only in the UI. In search, filter by tenant **before** scoring, or one customer's documents leak into another's answers *(OWASP A01)*.

### L3 · Orchestration: who decides the steps
**Does:** runs the steps, holds state, enforces limits, pauses for approval.

**Pick the shape by the task** *(Anthropic, Building effective agents; AIEFS orchestration-patterns)*:

| If… | Use | Size of code |
|---|---|---|
| The steps are known and fixed | **Workflow in plain code**: a function that calls step 1, 2, 3 | Tens of lines |
| Output of call N feeds call N+1 | Prompt chaining | ~10–15 lines |
| Inputs fall into types that need different handling | Routing: classify, then dispatch | ~10–15 lines |
| Independent sub-tasks | Parallel calls, then combine | ~10–15 lines |
| Quality improves with a critique | Evaluator-optimizer loop, max ~5 rounds | ~10–15 lines |
| The next step depends on what the last one returned | **One agent** with tools, a step budget and stop rules | A loop + tools |
| Truly separate specialist jobs, each needing a big context | Supervisor with 2–4 workers | Only with evidence it beats one agent |

**Pick the runtime by duration** *(AIEFS production-agent-runtimes)*:

| Task length | Runtime | Default tool |
|---|---|---|
| Under ~30 s | Request–response, stream the answer | Your web framework |
| Seconds to minutes, can be retried | Background queue + worker + dead-letter queue | Celery, RQ, Sidekiq, a cloud queue |
| Minutes to days, must survive crashes, waits for human approval | **Durable execution**: state saved after every step | Temporal, Restate, or LangGraph with a checkpointer |
| On a schedule | Cron + the above | Your platform's scheduler |

- **S–M:** plain code. No framework.
- **L:** a framework only for what you'd otherwise build yourself: typed state, resume, human interrupts (LangGraph); durable long jobs (Temporal). **Pick one.**
- **Upgrade when:** jobs run longer than a request can wait → queue. Jobs must resume after a crash or wait for approval → durable execution.
- **Traps:**
  - Multi-agent by default. It uses about **15× the tokens** of one agent; it paid off for Anthropic only on broad research tasks *(Anthropic, multi-agent research system)*. In a study of 1,642 traces from 7 multi-agent systems, failures came from unclear specs (42%), coordination (37%) and missing verification (21%) *(Cemri et al., 2025, via AIEFS)*.
  - A `while True` agent loop: a crash re-runs tools and re-bills calls. Log each step; give every loop a step and cost budget.
  - Retry storms: one failing service plus retries at every step multiplies load. Use capped retries and a circuit breaker.

### L4 · Context and data
**Does:** gets the right information in front of the model: documents, database rows, user history.
- **S:** files; keyword search (BM25) or embeddings in memory, or SQLite/DuckDB.
- **M:** **Postgres** for app data **and** vectors (pgvector) **and** full-text search. One database, backed up, with tenant filters.
- **L:** a dedicated vector database (Qdrant, Weaviate, Milvus, or a managed one) only when the trigger fires. An ingestion pipeline that is re-runnable and versioned (Part 6).
- **XL:** separate stores per need (warehouse for analytics, vector DB, cache), data contracts, lineage.
- **Upgrade when:** vector search p95 misses its budget **after** index tuning, or vectors reach tens of millions, or you need features Postgres lacks (e.g. advanced multi-vector search).
- **Memory for agents:** start with none. Then a summary of the conversation. Long-term memory only with provenance (where each memory came from) and a way to delete it; poisoned memory decays accuracy silently *(AIEFS agent-failure-modes)*.
- **Trap:** tuning the answer before checking that search finds the right passage. Measure recall@5 first *(Jason Liu)*. Details: Part 3, Blocks 1–5.

### L5 · Model gateway
**Does:** every model call goes through one place.
- **All sizes, day one:** a small module (50–100 lines) or LiteLLM that sets: pinned model id from config, timeout, retries with backoff, fallback model, output schema, a cost cap per request and per day, and logs every call to your traces.
- **L–XL:** a gateway service (LiteLLM proxy, or a cloud AI gateway) shared by all teams: routing small/large models, per-team budgets, caching, keys held centrally.
- **Upgrade when:** more than one service or team calls models.
- **Trap:** model calls scattered across the code. You can't swap a model, cap spend or see what happened. Details: Part 3, Block 11.

### L6 · Tools and actions
**Does:** lets the system read or change things outside itself: APIs, databases, files, browsers, code.
- **Read tools** (search, look up, fetch): fine with logging.
- **Write tools** (send, pay, update, delete): a person or a code rule approves; irreversible actions need a person *(OWASP LLM06, excessive agency)*.
- **Model-written code and browsers:** run in a sandbox (a container or a hosted sandbox) with no secrets and only the network it needs. Browser automation: Playwright.
- **Exposing tools to many agents:** MCP (Model Context Protocol) servers give one standard interface.
- **Design tools so mistakes are impossible:** clear names, few parameters, absolute paths, typed inputs. Anthropic spent more time on tools than on prompts for its SWE-bench agent *(Building effective agents)*.
- **Trap:** "success hallucination": the agent says the file was created after an error. Re-check the real state after every write *(AIEFS agent-failure-modes)*.

### L7 · Checks in code (the layer most diagrams forget)
**Does:** checks every model output before anyone sees or acts on it.
- Schema valid (Pydantic / JSON schema).
- Quotes match the source text; citations point to real passages.
- Numbers computed by code, not the model; the model's stated number matches the code's.
- Business rules (amount limits, allowed values, required fields).
- On failure: retry once with the error, or **abstain** with a reason. Never show an unchecked answer as checked.
- **Trap:** loosening a check to raise the "answered" rate. Watch confident-wrong on every change. Details: Part 3, Block 7.

### L8 · Inference: where models run
- **Default (S–L):** call an API (Anthropic, OpenAI, Google, or a cloud provider's hosted models).
- **Self-host only when one is true** (Part 4):
  1. the data legally or contractually can't leave your environment;
  2. volume is high enough that GPUs cost less than API calls (do the arithmetic in Part 4);
  3. you need a fine-tuned open model the APIs don't serve;
  4. you need to run offline or at the edge.
- **When self-hosting:** an inference server (vLLM or SGLang) with continuous batching and prefix caching; Kubernetes only if you already run Kubernetes or have several models and GPUs; otherwise a managed GPU platform.
- **Trap:** load testing with identical prompts. Caching makes it look great; real traffic is slower *(AIEFS inference-load-testing)*.

---

## The planes: built in week one, at every size

| Plane | What it covers in **every** layer | S (week one) | XL |
|---|---|---|---|
| **P1 Guardrails & security** | User input; retrieved text and tool results (untrusted data, never instructions); tool calls (allow-list, approval); output (escape, never pass to `eval`/SQL/shell; personal-data check) | Spend cap, no secrets in git, permission checks, untrusted-text marking | + policy engine (OPA) for rules, guardrail models, red-teaming, audit logs |
| **P2 Observability** | One trace per request: every step, model call, tool call, tokens, cost, time, check results | Log JSON lines per request, or a hosted tracer (Langfuse) | + OpenTelemetry across services, dashboards, alerts on what users feel |
| **P3 Evaluation & improvement** | Golden set, error analysis, the improvement loop, a regression gate in CI | A script that runs the golden set and prints the numbers | + experiment tracking (MLflow), production sampling into the golden set, scheduled evals |
| **P4 Cost & config** | Prompts and config as versioned files; model ids pinned; feature flags; spend caps | Prompts in the repo; one config file; a provider budget alert | + per-team budgets, flags service, canary rollouts of prompts and models |

---

## The complete stack at each size

| Layer | **S** weekend tool / prototype | **M** product with users | **L** growing product, a team | **XL** enterprise platform |
|---|---|---|---|---|
| L1 Client | CLI, notebook, Streamlit | Next.js/React web app | + public API | + mobile, integrations |
| L2 Edge | API key, HTTPS | Managed auth, per-object checks, rate limits | + API gateway, tenant quotas | + SSO (OIDC/SAML), audit logs |
| L3 Orchestration | Plain code | Plain code + background queue | + one framework if needed (LangGraph **or** Temporal) | + durable execution platform |
| L4 Context & data | Files, BM25 or in-memory vectors | Postgres + pgvector + full-text | + dedicated vector DB if triggered; ingestion pipeline | + warehouse, data contracts, lineage |
| L5 Gateway | A 50-line module | Module or LiteLLM library | LiteLLM proxy / AI gateway | Central gateway with team budgets |
| L6 Tools | Read-only functions | + write tools behind approval | + sandbox, MCP servers | + per-tool permissions, audit |
| L7 Checks | Schema + quote check | + maths by code, business rules | + full check suite per output type | same, owned per product |
| L8 Inference | API | API | API, maybe one self-hosted model | Self-hosted cluster where required |
| P1–P4 | Spend cap, JSON logs, eval script, prompts in git | + Langfuse, CI eval gate, budget alerts | + OpenTelemetry, MLflow, flags | + OPA, red-team, per-team cost |
| **Components to run** | **~3** | **~5** | **~8–10** | **15+** |
| **Hosting** | Your laptop or a free tier | A PaaS (Render, Fly, Railway, Vercel, Cloud Run) | PaaS or managed containers | Kubernetes, infrastructure as code, several regions |

## Upgrade triggers: when to add the big tools

| Add | Only when | Evidence to show |
|---|---|---|
| A dedicated vector database | pgvector search misses its latency budget after tuning, or tens of millions of vectors | p95 search time vs budget |
| An agent framework | You need typed state, resume or human interrupts and would otherwise write them yourself | The list of features you'd hand-build |
| Durable execution (Temporal) | Jobs run for minutes to days, must survive crashes, or wait for approval | Job duration; crash/retry cost |
| An API gateway (Kong, cloud) | Two or more services, or external API customers | Count of services and consumers |
| SSO (Keycloak, managed IdP) | A customer contract requires it | The requirement |
| Self-hosted inference (vLLM) | One of the four reasons under L8 | Cost arithmetic or the legal requirement |
| Kubernetes | Several services, several GPUs, and someone who can run it | Services count; ops capacity |
| A policy engine (OPA) | Permission rules are too many or change too often for code | Number of rules; change frequency |
| A guardrail model (NeMo Guardrails, Llama Guard) | Public-facing, open-ended input where code checks aren't enough | Red-team results |
| Multi-agent | One agent fails on a task that splits into independent big pieces, and a test shows the gain is worth ~15× tokens | Paired eval vs one agent |

## One request, traced through the layers

A user asks a support assistant: *"Can I get a refund for order 4471?"*

1. **L1** sends the question and the user's session. **L2** checks login, finds the user's tenant, checks the rate limit. *Trace starts.*
2. **L3** (a workflow) routes it: type = refund question.
3. **L4** looks up order 4471 **for this user only**, and searches the refund policy.
4. **L5** calls a small model with the policy passages and order data, asking for a structured answer: eligible yes/no, reason, quoted policy line.
5. **L7** checks the quote is really in the policy, the order date maths is done by code (days since delivery), and the answer agrees with the code.
6. The user confirms they want the refund. **L6** prepares the refund tool call; because it moves money, **a code rule** (amount under the limit, order eligible) or **a person** approves.
7. **P1** marked the policy text as untrusted data; **P2** logged every step with time and cost; **P3** samples this trace into next week's error analysis; **P4** pinned the prompt version and model id.

## Build order: thin through every layer, then deepen

1. **Week 1:** a walking skeleton through **all** layers at size S: client → one workflow → search → gateway → model → checks, with traces, an eval script and a spend cap.
2. **Then** run the improvement loop (Part 5). It will tell you which layer to deepen: usually L4 (search) or L7 (checks), rarely L8 (the model).
3. **Upgrade a layer only when its trigger fires.** Write the trigger evidence in a one-page decision record.

## How to judge any architecture diagram (yours or someone else's)
1. Is there a **check layer** between the model and the user?
2. Are guardrails, tracing and evals **across every step**, or a box at the end?
3. Does it default to a **workflow**, with an agent only where the steps can't be known?
4. Is there **one** tool per job?
5. Is every model call behind **one gateway** with a spend cap?
6. Where do **write actions** get approved?
7. For each large component: **what trigger** justified it?
8. Can one engineer run it? If not, who does?

Sources: Anthropic, "Building effective agents" and "How we built our multi-agent research system"; Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015); OWASP Top 10 and LLM Top 10 (2025); Jason Liu; AIEFS orchestration-patterns, production-agent-runtimes, agent-frameworks-compared, agent-failure-modes, inference-load-testing.

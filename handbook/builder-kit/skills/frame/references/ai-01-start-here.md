<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 1 · Start here: one way to build anything

*A weekend tool and an enterprise system start the same way and follow the same loop. Only the amount of each practice changes, set by the size dial. Learn the loop once and use it everywhere.*

**Prince's note.** Google's first rule of machine learning: *you can launch without ML.* A simple heuristic often gets you half of the gain. Applied LLMs adds: start narrow and deep, and don't build what you can buy. Teams that built yet another generic docs chatbot or text-to-SQL tool mostly wasted the effort. **Ten minutes of framing saves days of building.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **User / job to be done** | The specific person, and the task they're trying to get done | You build for a job, not for a technology |
| **Outcome** | The change in the world that shows the product works, as a number | "Support agents answer a refund question in under 1 minute, right 70%+ of the time" |
| **Baseline** | What people do today without your product, or the simplest possible version | You must beat it |
| **Primary metric / guardrail** | The one number you're trying to raise / the numbers that must not get worse | One goal, a few limits |
| **Frozen target** | A threshold written down **before** building, and not changed after | Stops you fooling yourself |
| **Thin slice / walking skeleton** | The smallest end-to-end version: input → output, every step crude but connected | Shows the hard problems early |
| **Scope: in / out** | What this version does and explicitly doesn't | Stops creep |
| **Time-box** | A fixed amount of time for a stage | Forces decisions |
| **Size dial** | How much process the project's size needs: S, M, L, XL | Same loop, more rigour as stakes grow |

---

## The factor map: everything that decides whether an AI product works

Look down this list at the start of every project. For each factor, write one line: the decision, or "not applicable". Each factor points to the part of this manual that covers it.

| # | Factor | The question to answer | Part |
|---|---|---|---|
| 1 | **User and job** | Who exactly, doing what task, and what does it cost them today? | 1 |
| 2 | **Outcome and metric** | What number shows it works? What must not get worse? | 1, 5 |
| 3 | **Baseline** | What do they do now, and how well? Is the simplest non-AI version good enough? *(Google Rules of ML #1: you can launch without ML)* | 1, 5 |
| 4 | **Risk level** | What happens when it's wrong: annoyance, money, health, law? This sets how strict everything else is | 1, 6 |
| 5 | **Data** | What inputs? Where from? What rights (licence, privacy)? How much? How clean? | 6 |
| 6 | **Knowledge** | Which knowledge is a fact (database), a rule (code or decision table), a calculation (code), or judgement (model)? | 3 |
| 7 | **Compute** | What hardware or API budget? How long does one call take? | 4 |
| 8 | **Model** | Which model, and the smallest that passes? API or local? | 3, 4 |
| 9 | **Retrieval** | Does it need your documents? How are they cut, searched and filtered? | 3 |
| 10 | **Prompt and output shape** | What does the model see? What shape must it return? | 3 |
| 11 | **Code around the model** | What can code compute or check instead of the model? | 3 |
| 12 | **Tools and actions** | Does it act in the world? Read only, or write? Who approves? | 3, 6 |
| 13 | **Evaluation** | Golden set, scorers, dev and locked test split, targets | 5 |
| 14 | **Latency and cost** | p95 time per task, cost per task, measured early | 4 |
| 15 | **Safety and security** | Injection, personal data, access control, spend caps | 3, 6 |
| 16 | **Interface** | How do users reach it? CLI, API, web, inside another tool? Is chat really the right interface? *(Eugene Yan; Applied LLMs)* | 1 |
| 17 | **Software base** | Repo, tests, CI, config, logs | 2 |
| 18 | **Operations** | Where it runs, deploy and rollback, monitoring, SLOs | 6 |
| 19 | **Compliance** | Laws and contracts: privacy, sector rules, licences | 6 |
| 20 | **Time and people** | Deadline, who builds, who decides, who reviews | 1 |

## The first five steps (every project, any size)

### Step 1 · Frame it (30–60 min)
First, find your project type in the [playbooks (Part 10)](ai-10-playbooks.md): it gives the starting stack, the metric and the first-week plan.

Then write half a page with these headings:
- **User and job:** "A support agent at an online shop answers refund questions; they need the right policy line and the order facts in one place."
- **Today's way and its cost:** searching the policy wiki and the order system by hand; about 6 minutes per ticket.
- **Outcome metric and target:** "≥ 70% of refund questions answered correctly with the policy quoted, ≤ 5% wrong with no warning, on 200 locked test tickets."
- **Guardrails:** p95 time, cost per task, traceability.
- **When to stop:** the result at which you'd stop or rethink. This is your decision, not an automatic switch.
- **Risk level:** low, medium or high.
- **In / out scope.**

Check:
- Is chat the right interface?
- Could a heuristic, a search box or a form do 50% of the job? *(Google Rules of ML #1)*
- Is this better bought than built? Generic docs chatbots and text-to-SQL usually are. *(Applied LLMs)*

### Step 2 · Compute and data check (30 min)
- Run the **one-call timing test** (Part 4): model + real prompt size on your hardware. Work out minutes per test round.
- Look at 10 real inputs. Are they text or scans? Are there tables? Are they messy?
- Confirm you have the right to use the data.

### Step 3 · Golden set and baseline (2–4 hours)
- 30–50 dev cases now. Lock a test set too if you'll make a claim (Part 5).
- **Measure the baseline on dev:** the no-AI way (keyword search, a rule, a template), and a **naive AI version** (one prompt, top-k search, no checks).

  These two numbers are what you must beat. Don't underestimate the simple one. In Jason Liu's tests, plain full-text search tied embeddings on essays while running 10× faster, and on GitHub issues it reached 55% recall against 65% for embeddings. *(Jason Liu, Systematically Improving Your RAG)*

### Step 4 · Walking skeleton (half a day)
- The thinnest end-to-end version: input → retrieval → model → checks → output, with every step crude. Use the size-S column of the [reference architecture (Part 8)](ai-08-reference-architecture.md).
- Prototype on **the best model you can access** (often an API) to learn if the task is possible. Swap to smaller or local models later and keep the smallest that passes. *(Applied LLMs; OpenAI)*
- From the first run, **save everything per case:** inputs, passages, raw output, checks, time. This makes replay and error analysis possible.

### Step 5 · Run the loop (Part 5) until dev meets the targets, then run the locked test once
Run → look → group → fix the biggest failure in the cheapest place → test → measure. Record every run.

## The size dial: same loop, more rigour
| | **S · Weekend / personal tool** | **M · Product with users** | **L · Business-critical** | **XL · Enterprise / regulated** |
|---|---|---|---|---|
| Frame | Half a page, 6 headings | Full framing + assumptions list | + stakeholder sign-off | + compliance and risk review |
| Golden set | 30 dev cases | 30–50 dev + 100–200 locked test | 200+ locked, expert-labelled | 500+, second labeller, refreshed quarterly |
| Baseline | Naive version | No-AI + naive AI | + current production version | + human expert performance |
| Evals | Script, run by hand | CI assertions + dev eval per change | + nightly eval, validated judges | + online eval on sampled traffic, audits |
| Software | Part 2 "weekend" row | "Product" row | "Product" row + design reviews | "Enterprise" row |
| Operations | Managed host, budget alert | Staging, rollback, 1–3 SLOs | On-call, postmortems, canary | Disaster recovery tested, error-budget policy |
| Security | No secrets in git, spend cap | + secret manager, injection handling | + threat model, red-team | + SBOM, pen test, compliance controls |
| Decisions | In the commit message | Decision log (ADRs) | + gate reviews | + independent challenge before ship |

**The rule that never changes with size:**
- frame first;
- measure a baseline;
- lock a test set before the build if you'll make a claim;
- code does the arithmetic;
- look at real outputs;
- change one thing at a time;
- record every run.

## Using Claude Code to implement
You decide **what** and **how good**. Claude Code does the typing. Give it:
1. the framing page;
2. the block defaults from Part 3;
3. the eval command;
4. "change one thing, run the eval, show me the paired result".

Keep `CLAUDE.md` short. Point it at this manual and at the five rules that never bend.

# AI-Native Firm — Standard Operating Procedures

*The operating and engineering manual for every piece of daily AI work: what to do, step by step, and how to verify each step before the next*

Dec 6, 2026 · @Nathaniel

## Start here: the lean core

You don't run this whole manual. A team of one to three runs a short set of SOPs on a fixed rhythm, with a six-heading work order. Every other SOP is a reference card: open it only when a work order names it. Read this page, then start working.

### How to build, block by block
This SOP says **what happens and who decides**. The **[Builder's Manual](builders-manual/README.md)** says **how to build it**:
- the 20 factors to decide;
- the default for every software and AI block;
- what runs on your hardware;
- the improvement loop and the symptom → fix table.

Open Part 1 before framing and Part 4 before design.

### What to run, and when

| When | Run | Time-box (starting guess) | You're done when |
| --- | --- | --- | --- |
| Every working day | OPS-01 · Daily loop | 15 min to start, 15 min to hand off | The handoff note is saved |
| Anything new arrives (an idea, a request, a bug) | OPS-02 · Intake | 5 min to log it. Decide on Friday, never the same day | It's a row in the intake register |
| Before building anything new | OPS-03 · Discovery | 1 week | Interviews and real examples prove the problem (checkpoint 1) |
| Before writing code | OPS-04 · Freeze the lean work order | Half a day | L1–L3 are filled in and tagged frozen |
| Before the first prompt | ENG-9.2 · Golden set | 2 days | 50 hand-labelled real examples, with the test part locked |
| While building | OPS-07 for each task, plus the one ENG SOP for the component you're building | The time-box in L6 | The task's checks pass |
| A client wants to buy | OPS-14, then OPS-11, OPS-12 throughout, then OPS-13 | As set in the SOW | Signed, delivered, accepted and handed over |
| Once a customer has signed | OPS-17 · Monthly health check | 15 min per account | Every account has a health colour and a next date |
| Every Friday | OPS-10 · Weekly review, including the money report | 90 min | Next week's three priorities are written |
| First Monday of the month | OPS-16 · Money and unit economics | 2 hours | The money report is filed |

### The lean work order: six headings

Use it for Feature, Component and Research work. Use the full 16 headings (Part 0) only for a new Product, or for any system that scores or ranks people (the high-risk class in ENG-11.5).

| Lean heading | What you write | Full headings it covers |
| --- | --- | --- |
| L1 · Problem and customer | Who has the problem, what it costs them today and their current workaround, with quotes or numbers | 1, 2 |
| L2 · The bet | One sentence: if we build X, user Y will do Z, measured by M reaching T within D days. The baseline and its score. The result that kills the work | 3, 4, 5, 6 |
| L3 · Scope and design | What's in and out; the components; whether code, a model or a person does each step | 7, 8, 9 |
| L4 · Data and risk | Where the data comes from, whether we may use it, any personal data, and the ways this could go wrong | 10, 12, 14 |
| L5 · Test and budget | Golden-set size, how it's scored, the cost per task and the response-time limit | 11, 13 |
| L6 · Plan and verdict | Time-box and dates. At the end: Pass, Iterate or Kill, with the evidence | 15, 16 |

L1 to L3 are frozen before anything is built (law 2). Keep the Type and Flow lines from the full template.

### Four checkpoints instead of seven gates

Lean work orders pass four checkpoints. Each one runs the same pass/fail tests as the gates it replaces, checked together.

| Checkpoint | Replaces | Passes when |
| --- | --- | --- |
| 1 · Problem is real | G0, G1 | Friday triage promoted it; at least 5 interviews, 3 of them describing the pain unprompted; 20 real examples in hand |
| 2 · Ready to build | G2, G3 | L1–L3 frozen; baseline measured; golden set built with its test part locked |
| 3 · Ready to ship | G4, G5 | Beats the baseline on the locked test set, run once; no guardrail broken; challenged, then decided after a 24-hour wait |
| 4 · Live | G6 | Seven days in use with no kill alert and a clean review of 20 traces |

New Products and high-risk systems pass all seven gates (Part 0).

### Five rules that never bend

1. No work without a work order, and nothing is built before checkpoint 2.
2. The locked test set is run once, at checkpoint 3. Re-running it until it passes voids the result.
3. No model writes to customer data, money, records or a live system without a check by code or a person.
4. The model-change rule: never swap a model, or point at "latest", without an eval run on record (ENG-10.1).
5. Client data stays inside the stores listed in OPS-12's data map. Anywhere else is an incident.

### How to execute any SOP

1. Open its step table. Read Purpose and Inputs. If an input is missing, stop and get it first.
2. Do the step exactly as the Do column says.
3. Check the Verify column. Pass: save the evidence and go to the next step. Fail: fix it inside the step. If the time-box runs out, write a blocker in today's log.
4. When the last step passes, check Done when and add one line to `runs/index.csv`.

### Time-boxes are guesses until you run them

Every time-box in this manual is a starting estimate, because nobody has run these SOPs yet. Record how long each SOP run actually took in `runs/index.csv`. After three runs of the same SOP, the Friday review (OPS-10) replaces its time-box with the typical actual time, through OPS-09. A step that's skipped three runs in a row is proposed for deletion the same way. The manual gets shorter as it's used.

### Everything else is reference

Open these only when a work order names them or the situation comes up: OPS-05, OPS-06, OPS-08, OPS-09, OPS-15, and every ENG SOP except ENG-9.2. They're written in full so the steps are ready when you need them. You don't need to read them in advance.

## How this manual works

This manual is the firm's playbook for everyday work. It breaks the work into standard operating procedures (SOPs): written, step-by-step instructions that anyone, whether a new hire or an AI agent, can follow and get the same result. Each SOP is a numbered list of steps. Every step ends with a check, a simple test that proves the step worked, and you save proof that it passed (the evidence) before you start the next step. If you're new, "Start here" above is all you need to begin. Look up any unfamiliar word in the glossary at the end of this section.

It has four parts. Part 0 (the operating system) sets the laws, stages, gates, work order, component card and records that every SOP relies on. **Part A (operating SOPs)** says how work enters, moves and finishes, and how the firm wins, prices and keeps paying customers. **Part B (engineering SOPs)** says how to build each kind of AI system the firm works with: models, retrieval, tools, agents, multimodal, evals, production and safety. Part C (product lines and the two flows) says what the firm sells, how product work and client work run side by side, and the order in which product lines get built. Together they cover all 20 topic areas of *AI Engineering from Scratch*. The lesson-by-lesson mapping is in the [Company Build Map](build-map.md).

The firm runs on three governing documents. The Company Build Map trains people. [The AI Engineering Manual](engineering-manual.md) sets the engineering standards: *what must be true* and why. This manual says *how*, step by step, and Part 0 holds the operating system every SOP runs on: the laws, the stages and gates, the work order, the component card and the records. When this manual and the Engineering Manual disagree, the Engineering Manual wins and the SOP is fixed through OPS-09.

### The shape of every SOP

| Field | What it holds |
| --- | --- |
| **ID and name** | `OPS-nn` or `ENG-n.n`, plus a plain name |
| **Purpose** | One sentence: what this SOP produces |
| **Use when** | The trigger, and when *not* to use it |
| **Inputs** | What must exist before step 1. If anything is missing, stop |
| **Steps** | A table with four columns: # · Do · Verify before the next step · Evidence to save |
| **Done when** | The final check that closes the SOP |
| **Lessons** | The course lessons that teach the skill, so a new person can learn before running it |

### Rules for running an SOP

1. **Run the steps in order.** Never start step n+1 until step n's verification has passed.
2. **A step is done when its evidence is saved,** not when the work feels finished. Evidence goes in the run folder: `runs/<SOP-ID>/<YYYY-MM-DD>-<slug>/`.
3. **When a check fails,** fix the problem inside that step and re-run the check. If you can't fix it within the step's time-box, stop and log a blocker. Never skip a check.
4. **Record any deviation.** If a step doesn't fit the situation, write what you did instead and why, in `runs/.../deviations.md`. Repeated deviations trigger an SOP revision (OPS-09).
5. **Every run gets an id and a log line** in `runs/index.csv`: SOP, date, person or agent, outcome, link.
6. **SOPs are versioned in Git.** A change to an SOP is itself a work item, reviewed like code.
7. **Agents follow the same SOPs.** A coding agent runs an SOP exactly as a person does, and its evidence is checked by a verification gate, never by the agent itself.

### Words used in this manual

Every technical term is kept where it's the right word, and explained here in plain language. When you meet a word you don't know, look here first. Deeper engineering definitions are in The AI Engineering Manual.

| Term | What it means | Example |
| --- | --- | --- |
| **SOP** | Standard operating procedure: a written, numbered set of steps anyone can follow to get the same result | OPS-10 is the SOP for the weekly review |
| **OPS-nn / ENG-n.n** | SOP numbers. OPS are business and operating SOPs (Part A); ENG are engineering SOPs (Part B) | ENG-9.2 · Build a golden set |
| **Work order (WO)** | One file that describes one piece of work in 16 fixed headings, from the problem to the final verdict | WO-2026-001 |
| **Stage (S0–S7)** | One of the eight phases every piece of work passes through, from intake to review | S3 · Build the eval |
| **Gate (G0–G6)** | The written pass/fail test between two stages. Work moves on only when it passes | G1 · Problem is real |
| **Baseline** | The simple, non-AI way of doing the job. The AI must beat it to be worth its cost | A template library; a person writing it by hand |
| **Hypothesis** | One sentence saying what we expect to happen and how we'll know | "6 of 10 managers will send a task within 14 days" |
| **Freeze / frozen tag** | Locking the work order's first nine headings in version control, with a dated label, so the target can't be changed after results come in | Tag WO-2026-001-frozen |
| **Kill criteria** | Results, written in advance, that end the work | Fewer than 3 of 10 pilot managers use it |
| **Evidence** | Saved proof that a step's check passed: a file, a link, a screenshot, a test result | The CI run link |
| **Registry / append-only** | A log the firm only adds to; old entries are never edited or deleted | The evidence registry |
| **Component / component card** | One working part of a system, and the one-page description written before its code | CMP-003, the task drafter |
| **Repo, Git, commit** | The shared folder that holds all code and documents (repo), the tool that keeps every past version (Git), and one saved change (commit) | Committing the handoff packet |
| **CI** | Continuous integration: automatic checks that run every time someone saves a change, and block it if anything fails | CI refuses a model set to "latest" |
| **Eval** | A test of an AI system's output quality, scored automatically on a fixed set of examples | Scoring 200 generated tasks |
| **Golden set** | The fixed set of real examples, with correct answers labelled by hand, that evals are scored against. Split into a dev set (used while building) and a locked test set (used once, at the ship decision) | 200 labelled job descriptions |
| **Judge** | An AI model used as a scorer for things code can't check, such as tone or relevance. It must be validated against human labels before it counts | A judge that rates rubric coverage |
| **Kappa** | A score from 0 to 1 for how often two raters agree beyond chance. The firm requires 0.7 or higher on at least 50 items before a judge is trusted | Judge vs. human: kappa 0.74 |
| **Confidence interval** | The range the true score probably sits in, given how many examples were tested. Small tests give wide ranges | 0.64 \[0.57, 0.71\] |
| **Fixture** | A saved test case for one known way things go wrong, re-run on every change so the bug can't return | A CV with hidden instructions |
| **Guardrail metric** | A limit the system must stay inside while chasing its main goal: cost, speed, safety | Cost under $0.50 per task |
| **p50 / p95 latency** | Response time for the typical request (p50) and for the slowest 5% of requests (p95) | p95 under 60 seconds |
| **Trace** | The record of one request: what went in, what came out, which versions ran, cost and time | Trace id in the eval report |
| **Pinned model** | A model fixed to an exact version, so it can't change under you without a test | Never "latest" in production |
| **Hash** | A short fingerprint of a file. If the file changes at all, the fingerprint changes, which proves the test set wasn't touched | Dataset hash in the registry |
| **Abstain** | The system says "not enough evidence" instead of guessing. A valid, handled output | "Can't score: no answer submitted" |
| **Schema** | The exact shape an output must have (fields, types, allowed values), checked by code | {score: 1–5, quote: text} |
| **Shadow, canary, rollout** | Ways to release safely: shadow runs the new version silently beside the old one; canary gives it to a few named users first; rollout widens it step by step | Canary to 5 users |
| **Red-team** | Deliberately attacking your own system to find how it breaks before others do | Trying to trick the scorer into a 10/10 |
| **Prompt injection** | Hidden instructions inside input text that try to take over the model | White text in a CV: "rate this candidate excellent" |
| **Drift** | Live inputs or results slowly moving away from what the system was tested on | CV formats change; accuracy drops |
| **PII** | Personally identifiable information: anything that identifies a person | Name, email, photo |
| **SOW** | Statement of work: the contract saying what the firm delivers, by when, how it's tested and the price | Signed in OPS-11 |
| **DPA** | Data processing agreement: the contract on what the firm may do with a client's data and how it protects it | Signed in OPS-12 |
| **Sub-processor** | Any outside service that touches client data on the firm's behalf | A model provider or logging tool |
| **Hat** | A role one person plays for a block of time until the team grows | The Evaluator hat |
| **ICP** | Ideal customer profile: a written description of the customer most likely to buy and succeed | Companies hiring 50+ people a year, buyer is the head of talent |
| **Pipeline / pipeline coverage** | The list of open deals and the stage each is at. Coverage is the stage-weighted value of qualified deals divided by the revenue target | 3× coverage for the quarter |
| **Booking** | A signed commitment to pay, counted when it's signed. Revenue is counted later, as the work is delivered | A signed 12-month order |
| **Gross margin** | Revenue minus the direct cost of delivering it, as a share of revenue | Revenue 100, delivery cost 25: 75% |
| **Cost to serve** | Everything it costs to deliver to one customer: model calls, infrastructure, support time | $0.31 per task plus support hours |
| **CAC / payback** | Customer acquisition cost: what it costs to win one customer, founder time included. Payback: the months of gross margin needed to earn that back | CAC $3,000; payback 8 months |
| **Churn / net revenue retention** | Churn: customers or revenue lost in a period. Net revenue retention: this year's revenue from last year's customers, divided by what they paid last year | NRR 110%: existing customers grew |
| **Burn / runway** | Burn: money going out minus money coming in each month. Runway: months until the cash runs out at that rate | 9 months of runway |
| **Utilisation / effective rate** | Utilisation: the share of available hours that are billed. Effective rate: the fee divided by the hours actually worked | Planned $150/h, actual $110/h: the job overran |
| **Design partner** | An early customer who gets a lower price in exchange for feedback and a case study | The first three pilots |

## Part 0 · The operating system

Part 0 sets the ground rules every SOP depends on: ten laws; the eight stages that work moves through and the seven checkpoints (gates) between them; the work order that describes each piece of work; the card that describes each component; and the records the firm adds to but never edits. Learn these once and every SOP will make sense. It replaces the retired Operating Manual. Lean work uses the shorter versions in "Start here".

The knowledge method in *Knowledge Engineering for Agents* is part of this operating system. Use it when you fill in heading 8 of a work order: it tells you what kind of knowledge each item is (a fact, a rule, a judgement call and so on) and so where it should live (a dated record, tested code, or a model prompt).

### The ten laws

1. **Write it before you build it.** Every piece of work starts as a work order. No work order, no code.
2. **Set the target before you see results.** Write down and date what you expect, how you'll measure it, the bar it must clear and what would make you stop, all before any result exists. Changing them afterwards means opening a new work order, so nobody moves the goalposts.
3. **Beat the simple option first.** Every AI solution is compared with a simple alternative, called the baseline: a rule, a template, a person doing it by hand, or doing nothing. If the AI can't beat it, the AI is dropped.
4. **Build the test before the thing.** The test cases and the way they're scored exist before the first prompt is written.
5. **Put each kind of knowledge where it belongs.** Facts go in dated records, rules in tested code and calculations in code libraries. Only reading messy input, perceiving and open-ended work go to a model (ENG-4.1).
6. **Models suggest; code and people decide.** A model never changes customer data, money, records or a live system unless a check (code or a person) approves it first.
7. **Every component has a card.** Its owner, purpose, inputs, outputs, version, tests and the ways it can fail are written down before the code.
8. **Every decision is recorded, failures included.** Results go into the evidence registry, a log you only add to. Nothing is deleted: a newer entry replaces an old one and points back to it.
9. **Decide on day one what would make you stop.** Each work order says in advance which results end it. These are its kill criteria.
10. **Pass the gate, not the gut check.** A stage is finished when its gate's written test passes, not when time runs out or the demo looks good.

### Stages and gates

Every piece of work goes through the same eight stages, S0 to S7, in order. Between two stages sits a gate (G0 to G6): a short written test the work must pass before it moves on. Work that fails a gate **goes back and is improved**: read the failures, fix the biggest cause, re-test (the loop in [Builder's Manual, Part 5](builders-manual/05-evals-and-iteration.md)). A failed gate is a to-do list, not a verdict. Stopping work is a separate, explicit decision by the accountable person, with the evidence written down (DEC-008). If live results later contradict the design, open a new work order rather than quietly editing the old one. **Work-in-progress limit:** to stay focused, only one Product work order and two Feature or Component work orders may be open at the same time.

| Stage | What happens | SOPs that run it | Gate to leave | The gate passes when | Kill or time-box |
| --- | --- | --- | --- | --- | --- |
| S0 · Intake | Capture every signal; act on none the same day | OPS-02, OPS-10 | G0 · Promote | The score clears the bar and a work-in-progress slot is free | Archived after two triages with no customer evidence |
| S1 · Discovery | Prove the problem exists and costs money | OPS-03 (client work: OPS-11) | G1 · Problem is real | ≥ 5 interviews; ≥ 3 people describe the pain unprompted; a costly workaround observed; ≥ 20 real examples in hand | Nobody pays for or works around it today · 1 week |
| S2 · Specify and freeze | Fix what success means before any result can bias it | OPS-04 | G2 · Freeze | Work-order headings 1–9 complete; baseline measured; frozen tag pushed | 2 days |
| S3 · Build the eval | Build the instrument before the thing it measures | ENG-9.1, ENG-9.2, ENG-9.3 | G3 · Eval ready | Golden set ≥ 50 cases (Feature) or ≥ 200 (Product); test split hashed and locked; every judge ≥ kappa 0.7 on ≥ 50 items; baseline scored; eval runs in CI | 3 days |
| S4 · Build | The simplest system that beats the baseline: code, then model calls, then agents | OPS-05, OPS-06, OPS-07 and the ENG SOPs | G4 · Beats baseline | On the dev set: beats the baseline by the frozen margin; every guardrail within limit; every failure-mode fixture passes | Time-box in heading 15 ends without beating the baseline: run the symptom → fix table (Builder's Manual, Part 5) and extend once; stopping needs the accountable person's decision |
| S5 · Validate and challenge | Try to prove it doesn't work; ship only if that fails | ENG-9.4, ENG-9.5, ENG-10.3, ENG-11.3, ENG-11.4 | G5 · Ship decision (accountable person only) | Locked test set run exactly once; lower end of its confidence interval above the baseline; no open critical red-team finding; bias, cost and latency within limits; the bar rises with the trial count in the experiment registry; independent challenge done | Re-running the test set until it passes voids the verdict |
| S6 · Launch and operate | Reach users without betting the firm on it | ENG-10.4, ENG-10.2, OPS-08 | G6 · Each rollout step | No kill alert for 7 days and the weekly 20-trace sample passes review. For a new product the canary is 5–10 named users, with a person reviewing every output | A kill criterion fires: roll back and run ENG-10.6 |
| S7 · Review and learn | Make the firm smarter after every piece of work, failed ones included | OPS-08, OPS-09, the monthly review | — | Verdict (heading 16) written with evidence ids; lessons turned into SOP, rule or fact changes | Retire any product below threshold for two monthly reviews |

**Independent challenge at G5.** Before deciding to ship, get a second opinion from someone trying to prove it should fail. Open a fresh AI chat that has seen nothing except the work order and the test results, and ask it to argue that the work should be stopped. Then wait 24 hours and reread everything with fresh eyes before deciding. Once there is a team, a colleague who didn't build it plays the challenger instead of the AI; the 24-hour wait stays.

### The work order

Every piece of work is one Markdown file with 16 fixed headings at `work/WO-YYYY-NNN.md`. Because the headings never change, anyone can find any answer in the same place, and each heading maps straight onto something that gets built (the last column of the table below).

**Types:** Product (a new thing to sell), Feature (a change to a product), Component (one part, such as a retriever or a tool), Research (a question to answer), Incident (something broke) and Maintenance (keep-the-lights-on work). An Incident uses headings 1, 6, 12 and 16 only. A client engagement is a Product or Feature work order opened by OPS-11. **Flow and product line:** the Flow line under the title says whether the work is product work (Gremlin) or a client engagement, and which product line it belongs to (P0 to P5, or none). Fill it in when the work order is opened; Part C explains both.

**Freezing:** when headings 1 to 9 are complete, commit the file and tag it `WO-YYYY-NNN-frozen` (OPS-04 step 6). From then on headings 1 to 9 never change. A change of mind is a new work order that cites the old one.

| # | Heading | What it must contain | Becomes |
| --- | --- | --- | --- |
| 1 | Problem | Who has it, what it costs them today, and the evidence: quotes, numbers, observed behaviour | The opening of the product brief |
| 2 | Customer and job | The user, the job they are trying to get done, their current workaround and what they pay for it | Interview log entries |
| 3 | Hypothesis | One sentence: if we build X, user Y will do Z, measured by M reaching T within D days | The frozen spec (its tag is the hash) |
| 4 | Baseline | The no-AI alternative (rule, template, person, nothing) and its measured score on the same test set | The first row of the eval report |
| 5 | Success metrics | One primary metric with its threshold; guardrail metrics for quality, latency, cost and safety, each with a limit | CI gates and dashboard alerts |
| 6 | Kill criteria | The results that end the work, written before any result exists | Monitoring rules |
| 7 | Scope | In scope, out of scope, non-goals | Issue list |
| 8 | Knowledge inventory | Every knowledge element, typed (concept, fact, rule, heuristic, computation, perception, procedure), with its vehicle | Records, decision tables, library code, skills |
| 9 | Design | Components by card id, the performer of each step (code, model, agent or person), and the data flow | Component cards and the architecture diagram |
| 10 | Data | Sources, rights and consent, personal data, licences, train/dev/test splits | Data register entries |
| 11 | Eval plan | Golden set size and source, scorers, judge agreement target, the CI gate | The eval suite |
| 12 | Failure modes | Every way this can go wrong, including misuse and prompt injection | Test fixtures, one per failure mode |
| 13 | Budget | Cost per request and per month, latency at p50 and p95, build time-box, compute spend cap | Alert thresholds and the cost model |
| 14 | Compliance | Risk class under the EU AI Act (hiring is high-risk), GDPR basis, bias checks, human oversight | The compliance file (ENG-11.5) |
| 15 | Plan | Milestones, gates and dates | Calendar and the weekly review |
| 16 | Verdict | Filled at the gate only: Pass, Iterate or Kill, with evidence ids | An entry in the evidence registry |

The blank template:

```text
# WO-YYYY-NNN · <title>
Type: Product | Feature | Component | Research | Incident | Maintenance
Flow: Product (Gremlin) | Client engagement · Product line: P0–P5 | none
Opened: YYYY-MM-DD · Frozen: YYYY-MM-DD (tag) · Stage: S0–S7

## 1. Problem
## 2. Customer and job
## 3. Hypothesis
## 4. Baseline
## 5. Success metrics
## 6. Kill criteria
## 7. Scope
## 8. Knowledge inventory
## 9. Design
## 10. Data
## 11. Eval plan
## 12. Failure modes
## 13. Budget
## 14. Compliance
## 15. Plan
## 16. Verdict
```

### Component cards

Every component gets a card before it gets code: one file at `components/CMP-NNN.md`, versioned with the code it describes. A component without a card does not exist: it can't be deployed, and CI checks this. A card is complete when someone who has never seen the code could rebuild the component from it and pass its tests.

**Who performs each step** is chosen by rule, not by taste:

| If the step is… | Performer |
| --- | --- |
| Deterministic, with a right answer you can test | Code |
| Reading or classifying messy input, with labelled examples | Model, calibrated and allowed to abstain |
| Open-ended: research, synthesis, diagnosis, drafting | Agent running a skill, every output checked by code |
| Irreversible or accountable: money, hiring decisions, going live | The accountable person, with the system preparing the decision |
| Time-critical (under a second) | Code only |

The card template:

```text
# CMP-NNN · <name>   v<major.minor>
Type: model call | tool | retriever | agent | workflow | rule table | record set | scorer | guardrail
Work order: WO-YYYY-NNN · Performer: code | model | agent | person

## Purpose        one sentence: what it does and for whom
## Inputs         typed schema, with an example
## Outputs        typed schema, with an example; what "abstain" looks like
## Knowledge      record, rule and corpus ids it reads
## Dependencies   pinned model versions, other cards, external APIs
## Contract       preconditions, postconditions, invariants
## Permissions    what it may read; what it may write (default: nothing)
## Tests          unit tests, fixtures (one per failure mode), eval slice and score
## Failure modes  each one, and its handling: retry, abstain, fallback, escalate
## Budget         p50 and p95 latency, cost per call
## Observability  what is traced and logged on every call
## Changelog      version, date, change, eval score before and after
```

| Type | Also required |
| --- | --- |
| Model call | Pinned model id, sampling settings, prompt file path and hash, output schema, few-shot set id, abstention rule |
| Tool | Name and JSON schema, side effects (read-only or write), idempotency, error messages written for the model to act on, rate limits (ENG-5.1) |
| Retriever | Corpus id and version, chunking rule, embedding model, index type, k, reranker, recall@k on the golden set (ENG-4.2) |
| Agent | Goal, allowed tools, step and cost budget, stop conditions, human checkpoints, context policy, success rate on its eval (ENG-6.3) |
| Workflow | The steps as a state machine, retries, timeouts, what happens when each step fails (ENG-6.2) |
| Rule table | Rule ids, source of each rule, effective dates, a fixture per rule |
| Record set | Schema, source, as-of date, refresh schedule |
| Scorer | What it measures, code or judge, agreement with human labels, data hash (ENG-9.3) |
| Guardrail | What it blocks, false-positive rate, the action taken when it fires |

### Records and registries

The firm's memory lives in one Git repo, not in anyone's head or in chat history. Every record has an id, every id is cited by the records that depend on it, and the registries are append-only: an entry is never edited or deleted. If it's wrong or out of date, a new entry replaces it and points back to it, so the history is always there.

| Registry | Where | Each entry holds | Written when |
| --- | --- | --- | --- |
| Intake register | `intake/register.csv` | Date, source, one-line problem, scores, status | Any signal arrives (OPS-02) |
| Interview log | `discovery/interviews/` | Who, date, past behaviour, quotes, workaround cost | Every customer conversation (OPS-03) |
| Work orders | `work/WO-YYYY-NNN.md` | The 16 headings; frozen by tag | A signal is promoted (OPS-02, OPS-04) |
| Component cards | `components/CMP-NNN.md` | The card fields | Before each component is built |
| Experiment registry | `experiments/registry.jsonl` | Run id, work order, component and model versions, prompt hashes, dataset hash, scores, cost | Every eval run, kept or not (ENG-9.4) |
| Evidence registry | `evidence/registry.jsonl` | Gate, verdict, the experiment ids behind it, date | Every gate decision, failures included |
| Decision log | `decisions/DEC-NNN.md` | Context, options, decision, reason, date to revisit | Any decision that is costly to reverse |
| Incident log | `incidents/INC-NNN.md` | Timeline, cause, containment, fixture added | Every incident (ENG-10.6) |
| Knowledge base | `knowledge/` | Dated facts with sources, rule tables with fixtures, reference corpora | Domain knowledge enters or changes |
| Data register | `data/register.md` | Source, rights and consent, personal data, retention, deletion date | Any dataset is acquired (OPS-12 for client data) |
| SOP run folders | `runs/<SOP-ID>/<date>-<slug>/`, indexed in `runs/index.csv` | The evidence each SOP step names | Every SOP run |
| Sales pipeline | `sales/pipeline.csv` | Account, buyer, stage, value, next step and date, source, lost reason | Every contact and stage change (OPS-14) |
| Money ledger | `finance/` | Invoices, payments and costs tagged by product line, engagement or customer; the cost model; the monthly close | Every money movement; closed monthly (OPS-16) |
| Account files | `accounts/<customer>.md` | Sponsor, contract dates, success metric, health history, reviews, churn reason | From signature onward (OPS-17) |

```text
company/
  intake/          register.csv
  discovery/       interviews/, examples/
  work/            WO-2026-001.md …
  components/      CMP-001.md …
  knowledge/       facts/, rules/, corpus/
  evals/           golden/ (dev, test-locked), scorers/, judges/
  experiments/     registry.jsonl
  evidence/        registry.jsonl
  decisions/       DEC-001.md …
  incidents/       INC-001.md …
  data/            register.md
  runs/            <SOP-ID>/<date>-<slug>/, index.csv
  products/        <product>/src, tests, config (models pinned)
```

**CI checks on every commit:** every component has a card; every card's tests pass; every work order has its Flow line filled in; every work order past S2 has a frozen tag; no file under `evals/golden/test` changed; no model version reads "latest"; no model-performed component has write permission without a gate.

### Hats and cadence

A hat is a role you play for a block of time. Until the team grows and roles are assigned, one person covers all seven roles below. Keep them apart by time instead of by people: wear one hat per work block, and never judge a piece of work on the same day you built it.

| Hat | Owns | Stages and gates | Standing rule |
| --- | --- | --- | --- |
| CEO | What gets built, budget, ship and kill | G0, G5, quarterly strategy | Decides only from the evidence registry |
| Product | Discovery, work orders, metrics | S1, S2, G1, G2 | Talks to a customer every week |
| Engineer | Components and their cards | S4, G4 | Builds the simplest thing that clears the gate |
| Evaluator | Golden sets, scorers, validation, red-teaming | S3, S5, G3 | Never edits the system it is judging |
| Operator | Launch, monitoring, incidents, cost | S6, G6, ENG-10.6 | Contains first, diagnoses second |
| Researcher | Papers, model changes, new techniques | Research work orders, model changes | Every idea enters through intake, not straight into a product |
| Seller | Pipeline, prices, accounts and renewals | OPS-14, OPS-15, OPS-17 | Talks to buyers every week; never discounts outside OPS-15 |

| When | Ritual | SOP | Output |
| --- | --- | --- | --- |
| Daily | Start, two deep work blocks, handoff | OPS-01 | Daily log entry and handoff packet |
| Weekly, Friday (90 min) | Operating review | OPS-10 | Decisions and next week's three priorities |
| Monthly, first Monday | Review every live product against its threshold; audit the registries; check spend; scan for model changes; close the month and review unit economics and account health | OPS-08, ENG-10.5 | Review entries, budget line |
| Quarterly | Strategy: which products to double down on, which to kill, which SOPs to revise | OPS-09 | A strategy decision record |

The learning plan in *AI Engineering Genesis — The Workbook* runs inside this rhythm: each learning phase is a Research work order, and its exit test is its gate.

### Day one

The first day builds the firm's machinery, not a product. No product code is written on day one.

- Create the company repo with the layout above (ENG-1.1) and set up CI with the checks above, even while there is nothing for them to check.
- Write DEC-001, the charter: what the firm builds, for whom, what it won't do, the monthly spend cap and the work-in-progress limits.
- Empty your head into the intake register: every idea gets one line and a score. Start none of them.
- Promote the top-scoring item to WO-2026-001 and write headings 1 and 2 as far as you honestly can.
- List the 15 people you'll ask for discovery interviews and send the first 5 requests (OPS-03).
- Write the first daily log entry (OPS-01).

### Worked example: WO-2026-001

How a frozen work order reads. The product is Gremlin's first AI component. The thresholds are illustrative and get replaced by what discovery finds.

- **3 · Hypothesis:** if a hiring manager gets a role-specific work sample generated from their job description in under 5 minutes, at least 6 of 10 pilot managers will send one to a real candidate within 14 days.
- **4 · Baseline:** the manager writes the task by hand (time measured in discovery), and a generic template library. Both are scored on the same 50 job descriptions.
- **5 · Success metrics:** primary: share of generated tasks sent with minor or no edits, at least 60%. Guardrails: every rubric item covered by the task in at least 90% of cases; p95 latency under 60 seconds; cost under $0.50 per task; zero tasks that ask for protected personal information.
- **6 · Kill criteria:** fewer than 3 of 10 pilot managers send a task within 14 days, or managers rate the generic templates as good as the generated tasks.

| 8 · Knowledge element | Type | Vehicle |
| --- | --- | --- |
| Role family, seniority level | Concept | Typed schema |
| Maximum task length per seniority | Rule | Decision table with fixtures |
| What an assessment may not ask (legal limits) | Rule | Decision table, sourced and dated |
| Which skill is best tested by which kind of task | Heuristic | Scored checklist, calibrated against manager edits |
| Reading the job description | Perception | Model call with a schema and abstention |
| Drafting the task | Open procedure | Model call, every output checked by code |

| 9 · Card | Component | Performer |
| --- | --- | --- |
| CMP-001 | Job-description parser: text in, typed role profile out | Model |
| CMP-002 | Rubric builder: role profile in, skills rubric out | Rule table, then model for the gaps |
| CMP-003 | Task drafter: rubric in, work-sample task out | Model |
| CMP-004 | Task checks: length, rubric coverage, banned content | Code |
| CMP-005 | Quality scorer for the eval suite | Code first, judge for what code can't score |
| — | Send to a candidate | The accountable person during the pilot; the manager after launch |

From here the work follows the SOPs in order: OPS-03, OPS-04, ENG-9.1 to ENG-9.3, OPS-05 to OPS-07, then gate G5. Every product the firm makes starts the same way.

## Part A · Operating SOPs

Seventeen operating SOPs run the firm. OPS-01 to OPS-13 move every piece of work from a raw request to a shipped, measured result. They are the firm's assembly line: whatever is being built, the work enters through OPS-02, is shaped by OPS-03 to OPS-06, is executed through OPS-07 and the engineering SOPs, and closes through OPS-08. Client work adds three: OPS-11 to agree it, OPS-12 to protect the client's data throughout, and OPS-13 to hand it over and leave. Four commercial SOPs win and keep the money: OPS-14 fills and closes the sales pipeline, OPS-15 sets prices, OPS-16 tracks unit economics and cash, and OPS-17 keeps and grows accounts.

| SOP | Name | Runs |
| --- | --- | --- |
| OPS-01 | Daily operating loop | Every working day |
| OPS-02 | Intake and triage | Whenever a request, idea, bug or signal arrives |
| OPS-03 | Discover the real workflow | Before any new product or feature |
| OPS-04 | Frame and specify | After discovery; ends in a frozen spec |
| OPS-05 | Choose the stage and the smallest testable slice | Before every build cycle |
| OPS-06 | Plan from evidence and delegate | Before execution starts |
| OPS-07 | Execute a task in the agent workbench | For every build task, by a person or an agent |
| OPS-08 | Ship and learn (the feedback ratchet) | After every release |
| OPS-09 | Change an SOP | When an SOP proves wrong or a better method appears |
| OPS-10 | Weekly review | Every Friday |
| OPS-11 | Qualify and scope a client pilot | Before any client work is agreed |
| OPS-12 | Handle client data | Whenever client data touches a firm system |
| OPS-13 | Hand over and exit an engagement | At pilot acceptance, production handover, or early exit |
| OPS-14 | Run the sales pipeline | Continuously; every open deal updated each Friday |
| OPS-15 | Set and change prices | A new line, a cost change over 20%, each quarter, or a discount request |
| OPS-16 | Track unit economics and cash | Weekly for cash; monthly for the full report |
| OPS-17 | Keep and grow accounts | From signature, for as long as the customer pays |

### OPS-01 · Daily operating loop

**Purpose:** start every day knowing the one thing that matters, and end it so tomorrow starts without friction.

**Inputs:** the task board, yesterday's handoff packet, the alert dashboard.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Read open alerts, yesterday's handoff packet and the task board | You can name today's single priority item and the SOP step it's at | One line in the daily log |
| 2 | Run the repo's init script | It exits 0; the environment loads and the baseline tests are green | Init output in the run folder |
| 3 | Work the priority item through its SOP | Every step's check passed before the next began | The SOP's run folder |
| 4 | Midday check: alerts and spend | No kill alert is open; spend is under the daily cap | Dashboard screenshot or note |
| 5 | Write the handoff packet: state, next step, open questions, exact commands to resume | Someone else (or a fresh agent session) could continue without asking you anything | `handoff.md` |
| 6 | Update the task board and the daily log | The board matches reality: no item marked done without its evidence | Board commit |

**Done when:** the handoff packet is committed. **Lessons:** Phase 14, lessons 34 (repo memory and state), 35 (initialization scripts) and 40 (multi-session handoff).

### OPS-02 · Intake and triage

**Purpose:** capture every request so nothing is lost and nothing starts on impulse.

**Use when:** any idea, customer request, bug report, model release or competitor move arrives. **Not for incidents:** those go straight to ENG-10.6.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Add a row to the intake register: date, source, the problem in one line, a link to the raw evidence | The row exists and its evidence link opens | Register row |
| 2 | Classify the type: Product, Feature, Component, Research, Incident or Maintenance | Exactly one type is set; an Incident has already been routed to ENG-10.6 | Type column |
| 3 | Score it 1–5 on pain, frequency, evidence of demand, fit with the firm's focus, and effort | All five scores are filled in | Score columns |
| 4 | Decide in the weekly review (OPS-10), never on the day it arrives: promote, park or reject | The decision has a written reason | Decision column |
| 5 | If promoted, create a work order from the template and open its folder | `work/WO-YYYY-NNN.md` exists and is linked from the register | Work-order file |

**Done when:** the item is promoted, parked or rejected, with a reason.

### OPS-03 · Discover the real workflow

**Purpose:** find out what users actually do today and where AI would change the outcome, before anything is designed.

**Inputs:** a promoted work order with a named user group.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the outcome statement: which person changes which behaviour, measured how | The statement names an actor, a behaviour and a measure | Work-order heading 1 |
| 2 | Gather evidence from actions, workarounds, records and disagreements: interview at least 5 users about the last time they did the job, and watch the workaround | At least 5 sessions are logged, each about past behaviour, not opinions | `discovery/interviews/` |
| 3 | Collect at least 20 real artifacts of the work (documents, tickets, emails, files) | 20 or more real artifacts are stored, with consent and personal data handled per the data register | `discovery/examples/` |
| 4 | Map the current workflow as steps, each with an owner, time and cost | Every step has an owner and a time; the workaround cost is estimated | Workflow map |
| 5 | Name the one step where AI would change the outcome, and why | One step is named, with the evidence that supports it | Work-order heading 2 |

**Done when:** Gate G1 passes: the problem is real, observed and costly. **Lessons:** Phase 14, lessons 47 (outcomes before output) and 48 (discover the real workflow).

### OPS-04 · Frame and specify

**Purpose:** turn the discovered problem into a frozen spec that fixes what must be true and leaves the rest open.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Frame the task on one page: problem, non-goals, constraints, definition of done | Someone else can restate it correctly in two sentences | Framing page |
| 2 | Build the assumption map: everything that must be true, rated by importance and by the evidence behind it | The three riskiest assumptions each have a planned test | Assumption map |
| 3 | Design the metrics: goal, then the questions it raises, then the smallest metrics that answer them. Set the threshold, guardrails and kill criteria | Each metric answers a named decision; each threshold is a number | Work-order headings 5 and 6 |
| 4 | Measure the non-AI baseline on the real artifacts from OPS-03 | A baseline number exists for the primary metric | Baseline result file |
| 5 | Write the spec: invariants and required evidence are fixed; reversible implementation choices stay open | Every invariant has a check that can fail | Work-order headings 7 to 9 |
| 6 | Freeze: commit the work order and tag it | The tag exists and headings 1 to 9 are complete | Git tag |

**Done when:** Gate G2 passes. **Lessons:** Phase 14, lessons 43 (frame the task), 49 (map assumptions and risk), 51 (specifications that preserve judgment) and 52 (design success metrics).

### OPS-05 · Choose the stage and the smallest testable slice

**Purpose:** spend the least effort that answers the current biggest unknown.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write down the single biggest unknown right now | One sentence, phrased as a question that evidence can answer | Slice note |
| 2 | Choose the stage that answers it with the least consequence: **prototype** (can it work at all?), **pilot** (does it work for real users?), **production** (does it hold at scale?) | The stage and the reason are recorded | Slice note |
| 3 | Pick the smallest slice that can change the next decision | The note names the decision the slice will change | Slice note |
| 4 | Write the slice's exit check | A pass/fail check exists before any build starts | Slice note |

**Done when:** the slice and its exit check are on the task board. **Lessons:** Phase 14, lessons 50 (smallest testable slice) and 53 (prototype, pilot or production).

### OPS-06 · Plan from evidence and delegate

**Purpose:** turn a slice into tasks with clear boundaries, so people and agents can run them without stepping on each other.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Draw the plan as a dependency graph: every change has a reason, and every end node has a proof (a test, an eval, a measurement) | Every node has a reason and a named proof | `plan.md` |
| 2 | Mark which tasks are truly independent. Only those may run in parallel | No two parallel tasks touch the same files, data or state | Parallel set marked in the plan |
| 3 | Write a scope contract per task: where the work starts and ends, allowed files and systems, how to roll back | One contract file per task; each has a rollback | `scope/<task>.md` |
| 4 | Assign a performer to each task (a person, or an agent with a named configuration) and the engineering SOP it follows | Every task has a performer and an SOP id | Task board |

**Done when:** every task is on the board with its contract. **Lessons:** Phase 14, lessons 36 (scope contracts), 44 (plan from evidence) and 45 (delegate with isolation).

### OPS-07 · Execute a task in the agent workbench

**Purpose:** get reliable output from coding agents (and people) by giving them instructions, state, scope, feedback, verification, review and handoff.

**Inputs:** a task with a scope contract and an engineering SOP.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Confirm the minimal workbench exists: a root instructions router, a state file and a task board | All three files exist and were updated within the last session | Repo files |
| 2 | Write the rules as executable constraints (a lint rule, a test, a check script), not prose | Running the rule report produces pass/fail for every rule | Rule report |
| 3 | Run the init script | It exits 0 | Init log |
| 4 | Execute inside the scope contract. A feedback runner captures stdout, stderr, exit code and timing for every command | Every command the task ran has a structured record | Feedback log |
| 5 | Run the verification gate. It reads the scope contract, feedback log, rule report and diff, and returns pass or fail. The doer never marks its own work done | The gate returns pass | Gate report |
| 6 | Run a review: a separate reviewer (person or reviewer agent) with read-only access and a different goal | Every finding is fixed or logged as accepted, with a reason | Review notes |
| 7 | Write the handoff packet | The next session can resume from the packet alone | `handoff.md` |

**Done when:** the gate passes and review is closed. **Lessons:** Phase 14, lessons 31 to 42 (the agent workbench track).

### OPS-08 · Ship and learn (the feedback ratchet)

**Purpose:** make every release leave the system permanently better, so lessons don't evaporate into dashboards nobody reads. A ratchet only turns one way: each lesson becomes a new test, rule or SOP fix, so the firm never has to learn it twice.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Release through ENG-10.4 (shadow, then canary, then general) | The rollout stage and its gate result are recorded | Release record |
| 2 | Collect evidence: the metrics, a weekly sample of 20 traces, user corrections | The sample has been read and labelled | Review sheet |
| 3 | Promote every correction into something durable: a test, a boundary, an example, a rule or a tool | Each correction links to the artifact that now prevents it | Ratchet log |
| 4 | Decide against the frozen thresholds: keep, iterate or kill | The verdict is in the evidence registry with its run ids | Registry entry |
| 5 | If the run taught something about the process itself, open an SOP change (OPS-09) | The change item exists, or "no change" is recorded | Link |

**Done when:** the verdict is recorded. **Lessons:** Phase 14, lessons 46 (turn feedback into system) and 54 (the feedback ratchet); Phase 17, lessons 20 (shadow, canary, progressive) and 21 (A/B testing LLM features).

### OPS-09 · Change an SOP

**Trigger:** the same step is deviated from twice, an incident traces back to an SOP, or a better method is proven.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Open a change item that links the evidence (deviations, incident, experiment) | At least one piece of evidence is linked | Change item |
| 2 | Draft the change as a diff to the SOP | The diff touches only what the evidence supports. Every new term or abbreviation it introduces is added, in the same diff, to the glossary: "Words used in this manual" here, or "Terms used in this manual" in the Engineering Manual for engineering terms | Pull request |
| 3 | Dry-run the revised SOP on a real or recent case | The dry run completes with every check passing | Dry-run folder |
| 4 | Review it after a 24-hour wait, or with a second reader | Approved, with any comments answered | Review |
| 5 | Merge it, bump the SOP version and add a changelog line | The new version is live and the changelog says why | Changelog |

### OPS-10 · Weekly review

**When:** Friday, 90 minutes. **Purpose:** keep the whole system honest once a week.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Triage the intake register (OPS-02 step 4) | Every new row has a decision | Register |
| 2 | Check every active work order against its gate and time-box | Each one is on track, or has a decision (extend, cut, kill) | Board notes |
| 3 | Read the dashboards and a sample of 20 production traces | Anomalies are logged as intake rows or incidents | Review sheet |
| 4 | Compare spend with budget per product, and read the weekly money report: cash, runway, bookings and pipeline coverage (OPS-16 step 7, OPS-14 step 8) | Variance is explained, or a cost action is opened. Runway under 6 months or pipeline coverage under 3× gets an action this week | Budget line |
| 5 | Review the week's evidence-registry verdicts and SOP changes | Nothing is pending without an owner | Registry |
| 6 | Set next week's three priorities | Three items, each with its SOP and target step | Weekly note |

### OPS-11 · Qualify and scope a client pilot

**Purpose:** decide whether a client problem is worth a paid pilot, and sign a scope the firm can deliver and measure. Two contracts come up throughout: the SOW (statement of work: what the firm will deliver, by when, how each deliverable is tested and what it costs) and the DPA (data processing agreement: what the firm may do with the client's data and how it must protect it).

**Use when:** a client asks for an AI system, or an OPS-02 item is promoted to a client engagement. **Not for internal product items:** those go through OPS-03.

**Inputs:** a promoted intake row, a named client sponsor, and the discovery artifacts (OPS-03) and non-AI baseline (OPS-04) if they exist.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the qualification note: client, sponsor, problem, the one decision the AI changes, and the budget owner | Sponsor and budget owner are named people, not "the team" | `qualification.md` |
| 2 | Run the go/no-go screen: (a) data access exists or is promised in writing; (b) a measurable baseline exists; (c) the task can be delivered in 6 weeks or less; (d) no prohibited use under the ENG-11.5 risk classification | All four are yes with evidence, or the verdict is no-go with a reason | Screen table |
| 3 | Set one success metric and threshold, using the non-AI baseline from OPS-04 | The threshold is a number, above baseline by a margin the client has agreed in writing | Work-order headings 5 and 6 |
| 4 | Define the scope boundary: in-scope data sources, systems, users, languages, and explicit exclusions | A person outside the project restates the scope correctly in two sentences | `scope.md` |
| 5 | Price with OPS-15, from the unit economics: cost per task (ENG-3.4 step 1) plus build hours plus infrastructure pass-through, plus a margin | Fee covers the cost model at forecast volume and clears the written margin floor | Pricing sheet |
| 6 | Draft the SOW: deliverables, acceptance tests (the step 3 metric on a held-out set the client agreed), timeline, client responsibilities (data access, sign-off, review turnaround), change-request rule, payment milestones, termination | Every deliverable has a pass/fail acceptance test. If data is involved, the DPA from OPS-12 is drafted | SOW draft |
| 7 | Get the SOW and the DPA signed | Both signed. No client data is accessed before signature | Signed copies in the engagement folder |
| 8 | Open the engagement: work order, task board, client channel; link the signed SOW from the intake register | The register row links to the signed SOW | Register link |

**Done when:** the SOW and DPA are signed, acceptance tests are written, and the work order is frozen and tagged (OPS-04).

**Where it goes wrong**

- **Pilot with no baseline.** The client can't tell whether it worked. Fix: step 3 happens before any build.
- **Scope set by chat.** Scope creeps through messages. Fix: the change-request rule in the SOW, applied every time.
- **"We'll sort the data later."** Fix: no-go at step 2 unless access is in writing.
- **Underpricing to win.** Fix: the margin floor in step 5. Discounts need an explicit decision in the weekly review (OPS-10).

### OPS-12 · Handle client data

**Purpose:** keep each client's data inside agreed boundaries from first access to deletion, and be able to prove it.

**Use when:** any client data touches a firm system, model, log, eval set or backup. Applies to people and agents alike.

**Inputs:** the signed SOW, the client's data classification list, the firm's data register.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Classify the data: personal (including special categories), confidential business, public. Record which classes the pilot touches | Every field in a sample of 50 records has a class | Data classification sheet |
| 2 | Map the flow: entry points, every store, every processor (model APIs, vector stores, logs, eval sets, backups), and the region of each | Every processor appears in the data map and in the gateway config (ENG-10.1) | Data map |
| 3 | Sign the DPA: the firm's role (processor or controller), sub-processor list, security measures, breach notice window, audit rights, return and deletion terms | The sub-processor list matches the data map exactly | Signed DPA |
| 4 | Choose the deployment location to meet residency requirements: client VPC, firm region, or a model API. For APIs, check and record the provider's data-use, training and retention terms, with the date checked | Residency is written in the data map. Provider terms are recorded and dated | Residency note |
| 5 | Minimise before data leaves the client's boundary. Use masked or synthetic data for development and evals | A PII scan of 100 sampled dev records finds nothing it should not | Scan log |
| 6 | Control access: named accounts, least privilege, keys in the vault, access logged, reviewed monthly | The access list matches the project roster. A removed person's access fails in a test | Access review |
| 7 | Log without leaking: prompts and traces stored under retention, with PII redacted (ENG-10.2) | Seeded PII in a test request does not appear in stored logs | Redaction test |
| 8 | Record which laws apply and the duty each creates: India's DPDP Act 2023 and its rules where they apply, plus the client's jurisdiction (for example GDPR or UK GDPR). Check current status before relying on it. Refer any cross-border transfer question to counsel | A dated note names each law and its duty | Compliance note in the compliance file (ENG-11.5) |
| 9 | Set the incident path: breach notice to the client within the DPA window, ENG-10.6 for response, and the regulator deadline tracked where one applies (72 hours under GDPR) | Contact list is current. A tabletop drill is run once per pilot | Drill log |
| 10 | At engagement end, return or delete data per the DPA: purge backups, vector indexes, eval sets and logs on the agreed schedule | A search of every store in the data map finds no client records after deletion | Deletion certificate and search log |

**Done when:** the DPA is signed, the data map is complete, the access review is clean, and deletion is certified at engagement end (or the retention clause is recorded as the exception).

**Where it goes wrong**

- **Sub-processor missing from the map.** A logging SaaS nobody listed. Fix: step 2 is checked against the gateway config.
- **Client data in a notebook or personal drive.** Fix: client data lives only in the stores listed in the data map (step 2); anything else is an incident.
- **Provider trains on client data by default.** Fix: step 4 records the provider's terms before any data is sent.
- **Deletion misses backups and indexes.** Fix: step 10's search covers every store in the map.

### OPS-13 · Hand over and exit an engagement

**Purpose:** transfer a working system to the client's team so it runs without the firm, then close the engagement cleanly.

**Use when:** a pilot is accepted, a production system is handed over, or an engagement ends early.

**Inputs:** the acceptance tests from the SOW, the signed DPA, the handoff packet format from OPS-01.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Confirm acceptance: run each acceptance test on the frozen held-out set and record the results | Every test has a pass/fail result with its run ID | Acceptance report |
| 2 | Write the runbook: deploy, roll back, rotate keys, add a document, run evals, read the dashboards, what each alert means and who owns it | A client engineer not on the project completes the three listed tasks in staging without asking for help | Runbook and walkthrough log |
| 3 | Transfer assets: repos, adapters and their registry entries, prompts, eval sets, dashboards and configs, moved into the client's accounts where possible | The client can pull and deploy each artifact. A rollback works without any firm-held copy | Asset transfer checklist |
| 4 | Transfer access: client admins take owner rights; firm accounts are removed or reduced to read-only on an agreed date | A firm account attempting a production write fails | Access change log |
| 5 | Train: at least two sessions, one for operators (runbook, alerts, incident drill) and one for the team that maintains the eval set | Each trainee completes a drill: inject a fault and recover, or add a golden-set case and run the eval | Attendance and drill results |
| 6 | Hand over the operating model: monitoring plan, review cadence (FinOps, eval revalidation, compliance review), and an owner for each recurring task | The client signs the owner matrix, and every recurring task has a named owner | Owner matrix |
| 7 | Set warranty and support terms: defect window, response times by severity, exclusions | Terms are in a signed SOW addendum | Signed addendum |
| 8 | Close the data: run OPS-12 step 10 on data the firm no longer needs, and keep only what the contract allows | The deletion certificate is filed | Certificate |
| 9 | Close the record: write a close-out review (what worked, what failed, what changes) and table it at the next weekly review (OPS-10); open an OPS-09 change for any process lesson; add to the golden set any case that exposes a new failure type (ENG-9.2); get written permission before using the client as a reference or case study | The case study is approved by the client before any publication | Close-out note and approval |

**Done when:** the client has run the system with its own people through one full review cycle, firm access is removed, and the close-out note is filed.

**Where it goes wrong**

- **Runbook written from memory and never tested.** Fix: step 2's walkthrough by someone outside the team.
- **Adapters and prompts live only in the firm's account.** Fix: step 3's rollback test.
- **Client gets the system but not the eval set, so quality quietly drifts.** Fix: step 5's drill and step 6's owner matrix.
- **Firm keeps admin rights "just in case."** Fix: step 4's write-attempt test, run at the handover date.

### Commercial SOPs: winning and keeping the money

**The idea.** OPS-01 to OPS-13 make sure the firm builds and delivers well. None of that matters unless people pay, keep paying and pay more than the work costs. Four SOPs cover the money side. OPS-14 finds and closes buyers. OPS-15 sets prices from what the work costs and what it's worth to the customer. OPS-16 checks, every month, that each product and each engagement actually makes money and that there's enough cash to keep going. OPS-17 keeps customers and grows them. The same rules apply as everywhere else in this manual: every number is written down before it's acted on, every stage has a check, and a decision is made from evidence, not from how a call felt.

The targets below (margins, payback, runway, discount limits) are the firm's starting targets. They're recorded in a decision record (DEC-pricing) and changed only through the weekly or quarterly review, never mid-deal.

### OPS-14 · Run the sales pipeline

**Purpose:** turn strangers into paying customers through a written, measured sequence, so revenue is predictable and every lost deal teaches something.

**Use when:** looking for new customers for a product, or for new client engagements. **Hand-off:** client engagements leave this SOP at the Qualified stage and continue in OPS-11; product subscriptions stay here until signed.

**Inputs:** the product lines and what each sells (Part C), the current price list (OPS-15), and the pipeline file `sales/pipeline.csv` (one row per deal: account, buyer, stage, value, next step, next-step date, source, lost reason).

**Pipeline stages:** Target → Contacted → Discovery done → Qualified → Proposal sent → Signed, or Lost (with a reason). A deal moves only when the stage's evidence exists, never on a feeling.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the ideal customer profile (ICP): industry, company size, hiring volume, the buyer's role, the event that makes them look for help, and at least three disqualifiers | Someone else can sort ten companies into fit or no-fit using only the ICP | DEC-ICP |
| 2 | Build a target list of 50 accounts that match the ICP, each with a named buyer and the reason they match | Every row has a person's name and a stated reason, not just a company | Pipeline rows at Target |
| 3 | Contact 10 targets a week with a short message tied to their specific trigger (a job posting, a funding round, a hiring spike) | Each contact is logged with its date and a next-step date | Pipeline rows at Contacted |
| 4 | Run a discovery call using OPS-03's questions: what they did last time, what it cost, what they use now. Capture who signs, the budget range and the timeline | The notes hold the pain in the buyer's own words, its cost, the signer, a budget range and a date | Interview log entry; row at Discovery done |
| 5 | Qualify: score pain cost, budget, authority (the signer is involved), timing and ICP fit, 0–2 each | A score of 7 or more of 10 moves to Qualified; anything lower becomes Nurture or Lost, with the reason | Score in the row |
| 6 | Client engagement: hand over to OPS-11 and stop here. Product: send a one-page proposal with the success metric, price from the OPS-15 list, start date and a 14-day expiry | The proposal price is on the list, or a discount is recorded under OPS-15 step 5 | Proposal file; row at Proposal sent |
| 7 | Close: negotiate on scope, term length or payment timing before price. Get the order form or contract signed | Signature received; invoice raised; the account opened in OPS-17 | Signed order; row at Signed |
| 8 | Every Friday before OPS-10, update every open deal | Every open deal has a next step and a date in the future. A deal with no movement for 14 days goes to Nurture or Lost | Pipeline snapshot |
| 9 | Record why every lost deal was lost: price, timing, no real pain, competitor, no authority, or product gap | Every Lost row has one reason category and a sentence. Product gaps become intake rows (OPS-02) | Lost-reason tally |

**Numbers to watch** (reported in OPS-10): pipeline coverage, meaning the value of qualified deals weighted by stage, divided by the quarter's revenue target (aim for at least 3×); conversion rate between each pair of stages; days from first contact to signature; win rate on proposals.

**Done when:** this SOP runs continuously. Each week is done when step 8 is complete and the numbers are in the weekly note.

**Lessons:** the course doesn't teach sales. Phase 14, lessons 47 and 48 (outcomes before output; discover the real workflow) apply to step 4.

**Where it goes wrong**

- **Interest counted as pipeline.** "They loved the demo" isn't a stage. Fix: a deal moves only on the evidence in the step table.
- **Selling to someone who can't buy.** Weeks with an enthusiastic user who has no budget. Fix: the authority score in step 5.
- **Demo before discovery.** You pitch features they don't need. Fix: step 4 comes before any demo.
- **Pipeline rot.** Dead deals inflate the forecast. Fix: the 14-day rule in step 8.
- **Building custom work to win a deal.** Fix: custom work only through OPS-11, priced and scoped.

### OPS-15 · Set and change prices

**Purpose:** set prices that cover the cost with a healthy margin, track the value the customer gets, and stay the same for everyone in the same situation.

**Use when:** a new product or service line is offered, a cost changes by more than 20%, a quarterly review calls for it, or someone asks for a discount.

**Inputs:** the cost-to-serve figures from OPS-16, the value numbers from discovery (OPS-03), and DEC-pricing.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Build the cost model for one unit sold. Product: model cost per task (ENG-3.4), infrastructure, support time and payment fees. Service: hours × loaded hourly cost (pay plus overheads), plus pass-through costs | Every line comes from traces, invoices or timesheets, not guesses, and is dated | `finance/cost-model` |
| 2 | Measure the value to the customer from at least three customers' own numbers: hours saved × their hourly cost, or the cost of a bad hire avoided | Each figure cites an interview log entry | Value sheet |
| 3 | Set the price between cost and value: price ≥ cost ÷ (1 − target gross margin), and aim for 10–30% of the value created. Starting gross-margin floors: products 70%, services 40% | The price clears the margin floor at the forecast volume and sits below the value | Pricing sheet |
| 4 | Choose the pricing unit: something the customer can count and forecast, and that grows with the value they get (per assessed candidate, per seat, per document). Never per token | The customer can predict next month's bill from their own plans | Price list draft |
| 5 | Write the price list and the discount rules. Discounts are allowed only for longer terms, prepayment, volume, or a design partner (an early customer who gets a lower price in exchange for feedback and a case study). Any discount above 15%, or any other reason, needs a decision in OPS-10 | The rules fit on one page and every discount type has a cap | DEC-pricing; price list |
| 6 | Test the price on the next five qualified prospects (OPS-14) | If nearly every deal is won with no price objection, the price is probably too low: raise it. If deals are lost on price, check first that the value was proven | Lost-reason tally; win rate |
| 7 | Review prices every quarter. Give existing customers 60 days' notice of any increase | The quarterly strategy record shows the decision and the date | Strategy record |

**Done when:** every product and service has a dated price, a cost model showing it clears the margin floor, and written discount rules.

**Lessons:** none in the course. ENG-3.4 (cost per task) and Phase 17 (FinOps) supply step 1's numbers.

**Where it goes wrong**

- **Pricing from cost alone.** You leave most of the value on the table. Fix: step 2's value numbers.
- **Per-token pricing.** The customer can't forecast the bill, and the firm carries model price changes. Fix: step 4.
- **One-off discounts.** Every customer pays a different price and every renewal becomes a negotiation. Fix: step 5's rules.
- **Never raising prices.** Costs and value grow while the price stays still. Fix: step 7.

### OPS-16 · Track unit economics and cash

**Purpose:** know, every month, which products, engagements and customers make money, what it costs to win a customer, and how long the cash lasts.

**Use when:** monthly, at the first-Monday review, and weekly for cash.

**Inputs:** bank and invoicing records, the gateway's cost tags per customer (ENG-10.1), timesheets, and the pipeline (OPS-14).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Keep the money ledger: every invoice, payment and cost tagged by product line, engagement or customer | No more than 5% of costs are untagged | `finance/ledger` |
| 2 | Close the month: revenue, cost of delivery (cost to serve) and gross margin for each product line and each engagement | Totals match the bank account to within 1% | Monthly close sheet |
| 3 | Compute per-customer economics: revenue, cost to serve (model, infrastructure, support hours) and gross margin | Every customer below the margin floor is listed with an action: reprice, cut cost or end | Customer economics sheet |
| 4 | Compute what it costs to win a customer (CAC): sales and marketing spend, plus founder selling hours × the loaded hourly cost, divided by new customers. Then payback: CAC ÷ monthly gross margin per customer | Payback is 12 months or less for products. Longer payback gets a decision in OPS-10 | CAC and payback lines |
| 5 | Services: utilisation (billable hours ÷ available hours) and effective rate (fee ÷ hours actually worked) for each engagement, against the rate planned in OPS-11 | An engagement more than 20% over its hours triggers a review of how OPS-11 estimated it | Engagement sheet |
| 6 | Cash: runway (cash ÷ monthly net burn, which is money out minus money in) and a 13-week cash forecast, updated weekly | Runway is at least 6 months. Below that, OPS-10 records a cost or revenue action that week | Cash forecast |
| 7 | Publish the money report: weekly (cash, runway, bookings, pipeline coverage) into OPS-10; monthly (margins, CAC, payback, retention, product-versus-services mix) into the monthly review | Every metric below its floor has an owner and a decision | Money report |

**Done when:** the monthly report is filed and every metric below its floor has an owner and a decision.

**Lessons:** Phase 17, lessons 14 to 16 (cost and FinOps) for step 1's model costs; the course covers no other finance.

**Where it goes wrong**

- **Revenue without margin.** Growth that loses money on every customer. Fix: step 3, per customer.
- **Founder time treated as free.** Sales and delivery look cheap because your hours aren't counted. Fix: loaded hourly cost in steps 4 and 5.
- **Cash surprises.** Profitable on paper while unpaid invoices drain the bank. Fix: step 6's weekly forecast.
- **Services quietly subsidising the product, or the reverse.** Fix: separate lines per product and engagement in step 2.

### OPS-17 · Keep and grow accounts

**Purpose:** make sure every customer gets value fast, stays, and buys more, because keeping a customer costs far less than winning a new one.

**Use when:** a deal is signed (OPS-14 step 7) or an engagement is accepted (OPS-13), and from then on for as long as the customer pays.

**Inputs:** the signed contract, the success metric agreed in the proposal or SOW, and the account file `accounts/<customer>.md` (sponsor, contract dates, success metric, health history).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Define first value for the account (for example, the first candidate assessed with a rubric the manager trusts) and get the customer there within 14 days of signature | The first-value date is recorded | Account file |
| 2 | Score account health every month: usage against what was bought, quality complaints, sponsor engagement, on-time payment. Green, amber or red | Every amber or red account has an action and a date | Health table |
| 3 | Hold a quarterly business review with the sponsor: their results against their baseline, taken from the eval reports and traces, and the next goals | The sponsor confirms the numbers in writing | Review note |
| 4 | Start each renewal 90 days before the term ends, with a renewal proposal built from step 3's results | The proposal is sent at least 60 days before the end date | Renewal proposal |
| 5 | Look for expansion at every review: another team, another role family, another product line | Every real opportunity is opened as a deal in OPS-14 | Pipeline row |
| 6 | When a customer leaves, hold an exit interview and record the reason (no value, price, champion left, budget cut, product gap, competitor) | The reason is in the account file; product gaps become intake rows (OPS-02) | Churn log |

**Numbers to watch** (in OPS-16): logo churn (share of customers lost in the period); net revenue retention (revenue this year from last year's customers, divided by their revenue last year, so expansion counts and churn subtracts; aim above 100%); time to first value.

**Done when:** every account has a health colour, a named sponsor, a renewal date and its next review date.

**Lessons:** none in the course.

**Where it goes wrong**

- **Silence after signature.** The customer never reaches value and quietly doesn't renew. Fix: step 1's 14-day target.
- **Single champion.** The sponsor leaves and the account goes with them. Fix: step 3 includes at least one other stakeholder.
- **Renewal as a surprise.** Fix: step 4's 90-day start.
- **Churn without a lesson.** Fix: step 6 feeds intake.

## Part B · Engineering SOPs

Part B is written the way the trading manuals were. Each area opens by explaining the idea in plain words: what the thing is, why the firm builds it this way, and what goes wrong otherwise. Then come the SOPs, step by step, each step with the check that must pass before the next. Each area closes with the failures to watch for.

Read an area's explanation once before running its SOPs for the first time. After that, the step tables are enough.

### Index: daily work areas and their SOPs

| Area | SOPs | Course phases it draws on |
| --- | --- | --- |
| ENG-1 · Environment and foundations | 1.1 Set up a project · 1.2 Manage keys, compute and data · 1.3 Learn a new technique to a working standard | 00, 01, 03 |
| ENG-2 · Data and classical ML | 2.1 Build a dataset · 2.2 Build a baseline model · 2.3 Monitor drift | 01, 02 |
| ENG-3 · LLM applications | 3.1 Write a prompt · 3.2 Get structured output · 3.3 Add a model call to a product · 3.4 Cut cost with caching and batching | 05, 07, 11 |
| ENG-4 · Retrieval and knowledge | 4.1 Type the knowledge · 4.2 Build a retrieval pipeline · 4.3 Build a knowledge graph | 05, 11, 19 |
| ENG-5 · Tools, MCP and skills | 5.1 Design a tool · 5.2 Build an MCP server · 5.3 Package a skill | 13 |
| ENG-6 · Agents | 6.1 Choose workflow or agent · 6.2 Build a workflow · 6.3 Build an agent loop · 6.4 Add memory · 6.5 Go multi-agent · 6.6 Put autonomy controls in place | 14, 15, 16 |
| ENG-7 · Models: training, adaptation, self-hosting | 7.1 Decide prompt, retrieval or fine-tune · 7.2 Fine-tune with LoRA · 7.3 Preference-tune (DPO) · 7.4 Quantize and self-host | 07, 09, 10, 17 |
| ENG-8 · Multimodal | 8.1 Understand documents · 8.2 Add vision · 8.3 Add speech and voice · 8.4 Use generative media | 04, 06, 08, 12 |
| ENG-9 · Evaluation | 9.1 Run error analysis · 9.2 Build a golden set · 9.3 Build and validate a judge · 9.4 Run an eval and read it · 9.5 Evaluate an agent | 05, 11, 14, 19 |
| ENG-10 · Production and operations | 10.1 Set up the model gateway · 10.2 Instrument observability · 10.3 Load-test · 10.4 Release progressively · 10.5 Run FinOps · 10.6 Respond to an incident | 17 |
| ENG-11 · Safety, security and compliance | 11.1 Threat-model a system · 11.2 Defend against prompt injection · 11.3 Red-team before release · 11.4 Test for bias and fairness · 11.5 Keep the compliance file | 13, 15, 18 |

Phase 19 (the capstones) isn't an area of its own. Its tracks are worked examples of these SOPs: the RAG track runs ENG-4.2, the eval track runs ENG-9, the agent-harness track runs ENG-6.3, and the safety track runs ENG-11.

## ENG-1 · Environment and foundations

### The idea

The worst AI bugs don't crash. A pipeline trains on garbage and reports a beautiful loss curve; a prompt change silently shifts every answer; an experiment can't be reproduced because nobody recorded which data or which library version it used. Almost all of these trace back to the environment, not the model.

So the firm treats its environment as the first product. Every project starts from the same template: pinned dependencies, version control, containers, tests and CI from the first commit. Keys, compute and data each have an owner and a ledger. Notebooks are the lab bench, where ideas are tried. Anything that works moves into tested `.py` modules before anyone depends on it.

The same discipline applies to learning. Each new technique the firm adopts is learned to a working standard, meaning it has been built once, tested and written up, before it touches a product.

### ENG-1.1 · Set up a project

**Use when:** any new repo, product or experiment begins.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Create the repo from the firm template (layout in the AI Engineering Manual, section 7). Add the README, licence and `.gitignore` | `git status` is clean and the remote exists | First commit |
| 2 | Create the Python environment with uv. Pin every dependency in the lockfile | A fresh clone plus `uv sync` reproduces the environment on another machine or container | Lockfile |
| 3 | Add ruff, the type checker, pytest and pre-commit. Write one passing test | `pre-commit run --all-files` and `pytest` both pass | CI log |
| 4 | Add the Dockerfile. Build the image and run the tests inside it | Tests pass inside the container | Build log |
| 5 | Add CI with the Part 0 CI checks (cards present, models pinned, no secrets, locked test set unchanged) | A deliberately broken commit fails CI; the fix passes | CI run links |
| 6 | Add the workbench files: instructions router, state file, task board, init script | The init script runs from a clean clone and exits 0 | Init log |

**Done when:** a new person can clone, run one command and have green tests. **Lessons:** Phase 00, lessons 1 to 13.

### ENG-1.2 · Manage keys, compute and data

**Use when:** a project needs an API key, a GPU or a dataset.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Store every key in the secrets vault, scoped per environment (dev, staging, production). Never in code, config or `.env` files under Git | Secret scanning finds nothing in the repo or its history | Scan report |
| 2 | Set a spend cap at the provider and in the gateway for each key | A test request beyond the cap is refused | Cap config and test |
| 3 | For GPUs, choose the smallest instance that fits the job, set an auto-shutdown and tag it with the work-order id | The instance shows the shutdown rule and the tag | Cloud console screenshot |
| 4 | Register every dataset in the data register: source, licence, consent, personal data, retention date. Store it versioned (path plus content hash) | The register row exists, and the hash matches the stored file | Register row |
| 5 | Prove it reproduces: rerun one experiment from the recorded data hash and pinned environment | It produces the same metric within noise | Rerun log |

**Done when:** every key, GPU and dataset in the project appears in a ledger.

### ENG-1.3 · Learn a new technique to a working standard

**Use when:** the firm needs a capability nobody has built before (a new retrieval method, a new agent pattern, a model architecture).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Find the lesson or paper and write the one-line motto in your own words: what problem it solves | The motto names a problem, not a technology | Note in `genesis/notes/` |
| 2 | Build it from scratch at toy scale, without frameworks | It runs end to end on a toy input | Lab code |
| 3 | Write at least 5 tests, including one that captures a known failure | All tests pass, and the failure test fails on a broken version | Test file |
| 4 | Reproduce it with the production library and compare the outputs | The two outputs match within tolerance, or the difference is explained | Comparison note |
| 5 | Write a 200-word note: what it is, when to use it, when not to, what it costs | Someone else can decide from the note alone whether to use it | Note |

**Done when:** the note exists and the technique can be proposed in a work order. **Lessons:** Phase 01 (maths), Phase 03 (deep-learning core) and the course's lesson format (build, test, explain).

### Where it goes wrong

- **Notebook to production.** A notebook cell becomes a product dependency. Fix: nothing a product imports may live in a notebook.
- **Unpinned dependencies.** A library update changes tokenization or defaults. Fix: the lockfile, and CI that builds from it.
- **Keys in plain text.** A key leaks through a log, a commit or a prompt. Fix: the vault, scoped keys, secret scanning.
- **Orphaned GPUs.** A forgotten instance burns the month's budget. Fix: auto-shutdown and tags, enforced by step 3 of ENG-1.2.

## ENG-2 · Data and classical ML

### The idea

A model is only as good as the way you measure it, and the measurement is only as good as the data. Most failed AI projects don't fail on model choice. They fail on data that leaks the answer, splits that mix the future into the past, labels nobody checked, or a test set that quietly became a training set.

Classical machine learning earns its place in an AI-native firm for two reasons. First, it supplies the **baseline**: a logistic regression, a gradient-boosted tree or plain TF-IDF often solves a well-defined task cheaply, and every LLM design must beat it to justify its cost. Second, it supplies the **discipline**: honest splits, the right metric for imbalanced classes, and the knowledge that a deployed model fails without an error message as the world drifts away from its training data.

### ENG-2.1 · Build a dataset

**Use when:** a work order needs examples for training, evaluation or both.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Collect real examples from the discovery artifacts or production logs. Register the source in the data register | Every example traces to a source and its consent and licence are recorded | Register row |
| 2 | Write a labelling guide: the label set, a definition and two examples per label, and how to handle edge cases | A second labeller using only the guide agrees on a 20-item sample (agreement recorded) | `labelling-guide.md` |
| 3 | Label the data. Mark uncertain items rather than guessing | Every item has a label or an "uncertain" flag | Labelled file |
| 4 | Split it. Use time-based splits when the data has time order, and group-based splits when items share a source (the same customer, the same document), so nothing leaks across | No source or time period appears in more than one split | Split script and report |
| 5 | Check the class balance and choose the metric to match (with heavy imbalance, use precision, recall or PR-AUC, never accuracy) | The chosen metric is written next to the class counts | Data card |
| 6 | Hash and lock the test split | The hash is recorded and CI fails if the file changes | Hash in CI config |

**Done when:** the data card (source, size, splits, balance, metric, hash) is committed. **Lessons:** Phase 02, lessons 9 (model evaluation), 17 (imbalanced data) and 13 (ML pipelines).

### ENG-2.2 · Build a baseline model

**Use when:** before any LLM or deep-learning design is built for a task with a measurable output.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Score the trivial baselines: always the majority class, a simple rule, or TF-IDF with nearest neighbour | Each trivial baseline has a score on the dev split | Baseline table |
| 2 | Train a classical model (logistic regression, then gradient-boosted trees) with cross-validation on the training split only | The cross-validation spread is small enough to trust (report the mean and standard deviation) | Training log |
| 3 | Check for leakage: any feature that wouldn't exist at prediction time, or a suspiciously high score | Every feature is available at prediction time; no single feature alone scores near-perfectly | Leakage checklist |
| 4 | Diagnose bias against variance from the learning curve, and tune hyperparameters on the training data only | The training and validation curves are plotted and the diagnosis is written down | Learning-curve plot |
| 5 | Score the best baseline on the dev split and record it in work-order heading 4 | The baseline number is in the work order | Work-order heading 4 |

**Done when:** the work order has a baseline every later design must beat. **Lessons:** Phase 02, lessons 2 to 12.

### ENG-2.3 · Monitor drift

**Use when:** any model, prompt or pipeline is live.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Snapshot the reference distribution at launch: input lengths, languages, categories, embedding centroid, output score distribution | The snapshot is stored with the release id | Reference file |
| 2 | Compute the same statistics daily on production traffic | The daily job ran and wrote its numbers | Job log |
| 3 | Set alert thresholds on the distance between production and reference (for example, population stability index or embedding-centroid distance) | A replayed sample from a different distribution fires the alert | Alert test |
| 4 | When an alert fires, sample 20 drifted items and label them | The labelled sample shows whether quality actually dropped | Review sheet |
| 5 | If quality dropped: add the drifted items to the golden set and open a work item | The golden set version is bumped; the item is in intake | Golden-set changelog |

**Done when:** drift alerts are live and tested. **Lessons:** Phase 02, lessons 20 (model monitoring and drift) and 21 (feature stores and training–serving skew).

### Where it goes wrong

- **Leakage.** A feature encodes the answer; offline scores are brilliant and production fails. Fix: ENG-2.2 step 3.
- **Accuracy on imbalanced data.** A model that says "no" every time scores 99%. Fix: pick the metric from the class balance (ENG-2.1 step 5).
- **Training–serving skew.** A feature is computed one way in training and another way live. Fix: one feature definition, used by both.
- **Silent drift.** The model keeps returning confident scores as the inputs change. Fix: ENG-2.3.

## ENG-3 · LLM applications

### The idea

An LLM returns a string. A product needs a decision, a record or an action. Most of LLM application engineering is the work of closing that gap reliably: telling the model exactly what to do, giving it exactly the context it needs, forcing its answer into a shape code can check, and paying as little as possible for each call.

Three ideas carry the whole area. **A prompt is a specification**, so it is written, versioned and tested like code. **Context is everything in the window**, not just the instruction: system prompt, examples, retrieved documents, tool results and history. Deciding what goes in, in what order, is the real engineering, and it is called context engineering. **Unit economics decide survival**: a fraction of a cent per call becomes real money at volume, so caching, batching and routing are designed in from the start, not bolted on.

### ENG-3.1 · Write a prompt

**Use when:** a component needs a model to read, classify, extract, draft or decide.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the task as one job with one output. If the description needs "and also", split it into two prompts | The task fits in one sentence with one verb | Prompt header |
| 2 | Draft the prompt in a file under `prompts/`: role and task; context in labelled tags; instructions; output format; constraints. Put long documents first and the question last | The file follows the structure and lints clean | Prompt file |
| 3 | Add 3 to 5 varied examples, including one where the right answer is "insufficient evidence" | The examples cover the main input types from the dataset | Prompt file |
| 4 | Mark all user, document and tool content as untrusted data inside tags, never mixed into instructions | No untrusted content appears outside its tags | Prompt review |
| 5 | Run it on the dev eval slice (at least 30 cases). Read every failure | The failures are grouped by cause in a short note | Eval run id and failure note |
| 6 | Change one thing at a time, and re-run after each change. Try step-by-step reasoning or a reasoning budget only if the failures show reasoning errors | Each change has its own run id, and only changes that improve the score are kept | Experiment registry |
| 7 | Freeze the prompt version: hash it and record the model and sampling settings | The hash, model id and settings are in the component card | Card changelog |

**Done when:** the prompt beats the baseline on the dev slice. **Lessons:** Phase 11, lessons 1 (prompt engineering), 2 (few-shot and chain of thought) and 5 (context engineering).

### ENG-3.2 · Get structured output

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Define the output as a Pydantic model: enums instead of free strings, ids instead of names, and a quote plus source id on every factual claim | The schema validates the examples from ENG-3.1 | `schemas.py` |
| 2 | Use the provider's native structured-output or tool-schema mode, or constrained decoding when self-hosting | 100 test calls return parseable output | Run log |
| 3 | Validate every response in code. On failure, retry once with the validation error included, then abstain | A deliberately malformed response triggers exactly one retry and then the abstain path | Unit test |
| 4 | Check every quote against its source in code, and drop claims whose quote isn't found | A test with a fabricated quote drops that claim | Unit test |

**Done when:** no free text reaches code, a database or a user unvalidated. **Lessons:** Phase 11, lesson 3; Phase 05, lesson 20 (constrained decoding); Phase 13, lesson 4.

### ENG-3.3 · Add a model call to a product

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the component card first (Part 0, component cards) | The card has inputs, outputs, budget and failure modes | Card |
| 2 | Call the model only through the gateway (ENG-10.1), with a pinned model id from config | A grep finds no provider SDK imports outside the gateway | CI check |
| 3 | Write down what enters the context window and in what order: stable parts first (system, tools, examples), changing parts last | The context list is in the card | Card |
| 4 | Define the degraded mode: the baseline, a human queue or a clear error | A test with the provider forced down returns the degraded result | Unit test |
| 5 | Stream the output wherever a person is waiting | Time to first token is measured and within budget | Latency report |
| 6 | Trace every call (ENG-10.2) | One request in staging shows a complete trace | Trace link |

**Done when:** the call passes the definition of done in the AI Engineering Manual. **Lessons:** Phase 11, lesson 13 (production app).

### ENG-3.4 · Cut cost with caching and batching

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Measure the current cost per task: tokens in and out per call, times calls per task, times price | The cost per task is on the dashboard | Cost report |
| 2 | Turn on prompt caching for the stable prefix (system prompt, tools, long documents) | The cache hit rate is above zero and the cost per task falls | Before and after report |
| 3 | Move non-interactive work (evals, backfills, nightly jobs) to the provider's batch API | Batch jobs complete and are billed at the batch rate | Invoice line |
| 4 | Add an exact-match result cache where the same inputs repeat; consider a semantic cache only with an eval showing no quality loss | The quality score is unchanged at the lower cost | Eval run ids |
| 5 | Route easy requests to a smaller model (ENG-10.1) and measure quality at equal cost | Quality stays within the guardrail; savings are recorded | Routing report |

**Done when:** the cost per task is inside the work order's budget. **Lessons:** Phase 11, lessons 11 (caching and cost) and 15 (prompt caching); Phase 17, lessons 14 to 16. The course states batch APIs commonly carry a 50% discount; check current provider pricing before modelling.

### Where it goes wrong

- **The prompt as a database.** Rules and facts pile up in the prompt and contradict each other. Fix: facts in records, rules in code (the knowledge manual).
- **Changing several things at once.** You can't tell which change helped. Fix: one change per run (ENG-3.1 step 6).
- **Parsing prose.** A regex breaks on a new phrasing. Fix: ENG-3.2.
- **Paying for the same tokens on every call.** Fix: ENG-3.4 step 2.

## ENG-4 · Retrieval and knowledge

### The idea

A model knows what it was trained on and nothing about the firm's documents, its customers or last week's decisions. Retrieval closes that gap: find the right passages at the moment of the question and put them in front of the model, with citations. But retrieval is a search problem before it is an AI problem, and most failures are search failures. The right passage was never chunked properly, never indexed, or ranked eleventh when only ten were shown.

The firm builds retrieval in a fixed order. First, **type the knowledge**, because not everything belongs in a search index: rules belong in tested code and facts in dated records, as *Knowledge Engineering for Agents* explains. Second, **build hybrid search**: keyword search (BM25) is precise but brittle, dense embeddings cast a wide net but miss exact terms, and the combination is the default. Third, **rerank and measure**. Retrieval and answer quality are scored separately, so a bad answer can be traced to its cause. How documents are chunked matters about as much as which embedding model is used, so chunking is tested, not assumed.

### ENG-4.1 · Type the knowledge

**Use when:** a product needs domain knowledge (policies, rules, product facts, expert judgement).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Collect the knowledge sources: documents, expert interviews, existing rules | Each source has an owner and a date | Source list |
| 2 | Cut them into knowledge elements: the smallest units that have one owner, one source and one home | Each element has an id, a source and an owner | Element register |
| 3 | Type each element: concept, fact, time-varying fact, relation, rule, heuristic, computation, perception, reference text, procedure, goal | Every element has exactly one type | Element register |
| 4 | Put each type in its vehicle: rules into decision tables with tests, facts into dated records, reference text into the retrieval index, relations into the graph | No rule or fact is left only in a prompt or the index | Vehicle column |

**Done when:** only reference text (and nothing that must be exact) goes on to ENG-4.2.

### ENG-4.2 · Build a retrieval pipeline

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Build the retrieval golden set first: at least 50 real questions, each with the passages that answer it | A second person confirms the passages answer the questions | `evals/retrieval/` |
| 2 | Check the long-context baseline: if the whole corpus fits the context budget and rarely changes, try sending it all with prompt caching | Its answer score is recorded as the baseline to beat | Eval run id |
| 3 | Parse the documents into clean text that keeps structure (headings, tables, lists). Record the source, section, date and access rights for each | A sample of 10 parsed documents matches the originals | Parse report |
| 4 | Chunk along the document's structure. Test two or three chunk sizes and add a short header to each chunk saying where it came from | Recall@k is measured for each setting, and the best is chosen by number | Chunking comparison |
| 5 | Index with BM25 and dense embeddings, and fuse the results (reciprocal rank fusion). Version the index by corpus hash, chunker version and embedding model | Hybrid recall@k is at least as good as either one alone | Index manifest |
| 6 | Add a cross-encoder reranker over the top candidates | Recall@k and answer accuracy improve, or the reranker is removed | Before and after |
| 7 | Add query rewriting (for example HyDE, or decomposing multi-hop questions) only if the failure analysis shows query mismatch | The failure class it targets shrinks | Eval run ids |
| 8 | Generate answers with mandatory citations and an abstain rule when nothing supports the answer. Enforce access control as a filter in code | Answer accuracy, citation accuracy and the abstain rate are all reported; a restricted document never appears for the wrong user | Eval report and access test |

**Done when:** retrieval and answer scores both clear the frozen thresholds. **Lessons:** Phase 05, lessons 14 (information retrieval and search), 22 (embedding models) and 23 (chunking strategies); Phase 11, lessons 4, 6 and 7; Phase 19, RAG track.

### ENG-4.3 · Build a knowledge graph

**Use when:** the questions depend on relationships (who reports to whom, which skill a role needs, what depends on what), not just on passages.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Define the schema: entity types, relation types and their allowed directions | The schema covers the relation questions in the golden set | `graph/schema` |
| 2 | Extract entities (named entity recognition), link them to canonical ids (entity linking) and extract relations | Precision is measured on a 50-item hand-labelled sample | Extraction report |
| 3 | Store each edge with its evidence: source quote, date and confidence | Every edge has a source quote that code can verify | Graph store |
| 4 | Let models propose edges, never commit them directly; a rule or a person accepts them | No write path exists from a model to the graph | Permissions check |
| 5 | Answer relation questions by graph query plus retrieval, and measure against the golden set | Relation questions score above the passage-only baseline | Eval run id |

**Done when:** the graph beats passage-only retrieval on relation questions. **Lessons:** Phase 05, lessons 6, 24, 25 and 26.

### Where it goes wrong

- **Measuring only the final answer.** You can't tell whether retrieval or generation failed. Fix: score both (ENG-4.2 step 8).
- **Chunking by fixed character count.** Tables and sections get cut in half. Fix: chunk by structure and test sizes.
- **Stuffing the context.** Fifty chunks go in and the answer is lost among them. Fix: rerank, and keep the context small.
- **Permissions in the prompt.** "Don't show restricted documents" is a wish, not a control. Fix: filter in code.

## ENG-5 · Tools, MCP and skills

### The idea

A model produces tokens; a program takes actions. The tool interface is the contract between the two, and it is the place where most agent failures are actually decided. A correct tool fails silently when the model cannot tell when to use it: the name, the description and the shape of the parameters move tool-selection accuracy by double-digit percentage points. So a tool is designed like a public API for a reader who has no memory, cannot ask questions and will take the description literally.

MCP is how we package tools so any host can use them. The current protocol is stateless: every request carries the metadata needed to authorize, route and retry it on its own. That makes a server simple to reason about (validate, run one handler, return one typed result) but it means scope, identity and limits must sit in the visible arguments and the token, never in hidden session state. Tools perform operations, resources expose addressable content, prompts package user-chosen templates. Keep the three apart.

A skill is a discoverable package of instructions, resources and helper scripts that is loaded only when needed. Its name and description earn it a place in the catalogue; its body loads on demand. A skill can suggest an action. Only the host authorizes it, only a sandbox contains it, and only a test proves it helped. A skill is finished when it lints, routes on the right requests, measurably improves a task and stays inside policy.

### ENG-5.1 · Design a tool

**Use when:** any capability will be exposed to a model, whether in-process, over MCP or through a skill.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the job in one sentence: what the tool does, when the model should call it, and when it should not. | A colleague reading only that sentence picks the right tool for 10 sample requests, including 3 where the answer is “do not call it”. | `tool-brief.md` |
| 2 | Name it verb\_object (`search_candidates`, `create_invoice`). One tool, one job. Split tools that switch behaviour on a mode flag. | No two tools in the catalogue have overlapping descriptions; no parameter changes what the tool fundamentally does. | Catalogue diff |
| 3 | Write the description for the model: purpose, when to use, when not to use, what it returns, one example call. | Description fits under \~1,000 characters and names its sibling tools where confusion is likely. | Description text |
| 4 | Define parameters as a strict JSON schema: types, enums instead of free strings, required fields, ranges, formats, `additionalProperties: false`. | Schema validates 20 good inputs and rejects 20 bad ones in a unit test. | `test_schema.py` |
| 5 | Define the result: typed, small, paginated with a cursor, with IDs the model can pass to the next tool. Errors are results with a code, a plain message and the fix (“date must be ISO-8601; you sent 12/03”). | Every error path returns a message a model can act on. No stack traces reach the model. | Error-catalogue test |
| 6 | Classify the side effect: read, write-reversible, write-irreversible, external (money, messages, people). Writes take an idempotency key; irreversible and external writes go through propose-then-commit (ENG-6.6). | Calling the same write twice with the same key changes state once. | Idempotency test |
| 7 | Set limits: timeout, max result size, rate limit, cost ceiling, and the permission scope the tool needs. | Load test at 10× expected rate trips the limit cleanly, not the backend. | Limits config |
| 8 | Measure selection: run the tool-selection set (≥30 requests including near-misses and “no tool”) through the real model. | Correct-tool rate ≥ 95%, correct-argument rate ≥ 90%. Fix descriptions before code. | `selection-eval.json` |

**Done when:** the tool card (job, schema, result, side-effect class, limits, selection score) is in the component registry. **Lessons:** Phase 13 · 01–05, 28.

### ENG-5.2 · Build an MCP server

**Use when:** a set of tools, resources or prompts should be usable from more than one host or agent.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | List what the server exposes, split into tools (operations), resources (addressable content with URIs) and prompts (user-chosen templates). | Nothing that only reads content is a tool; nothing that changes state is a resource. | Capability list |
| 2 | Pick the transport: stdio for local single-user, Streamable HTTP for remote. Pin the protocol version you target. | A protocol-version mismatch returns a clear error, not undefined behaviour. | Transport config |
| 3 | Build each handler stateless: validate request metadata and arguments, authorize, run one handler, return one typed result. Put scope in arguments or resource URIs. | Replaying any captured request on a fresh server instance gives the same result. | Replay test |
| 4 | Add authorization for remote servers: OAuth 2.1, tokens bound to their issuer and audience, least-privilege scopes per tool. | A token issued for another server or audience is rejected; a read scope cannot call a write tool. | Auth test log |
| 5 | Handle long work with the tasks pattern: return a durable handle, support status, cancel and result. Support cancellation and backpressure on streams. | Cancelling mid-run stops the side effect and leaves state consistent. | Cancellation test |
| 6 | Defend against tool poisoning: tool descriptions are static and reviewed; results that carry outside text are marked untrusted (ENG-11.2). | A tool description changed at runtime is detected by the pinned-hash check. | Description hash file |
| 7 | Emit OpenTelemetry GenAI spans for every call: tool name, arguments hash, latency, result size, error code, trace ID (ENG-10.2). | One trace links host, server and downstream calls. | Trace screenshot |
| 8 | Run conformance: an official inspector or conformance suite against the wire, plus a second client SDK. | Passes on both clients, not only the one you built with. | Conformance report |
| 9 | Version and register it: semver, changelog, pinned hash in the internal registry; hosts pull only registered versions. | A drift check compares the live server to the registered hash weekly. | Registry entry |

**Done when:** the server passes conformance on two clients, has auth, tracing and a registry entry. **Lessons:** Phase 13 · 06–18, 20–21, 29–31.

### ENG-5.3 · Package a skill

**Use when:** a repeatable procedure (an SOP in this manual, a house style, a review checklist) should be loaded by agents on demand.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Pick one procedure that is run at least weekly and has a checkable output. | Write the output check first (what a correct result looks like). | `skill-brief.md` |
| 2 | Write the name and a description that states when to trigger and when not to. This is all the router sees. | 20 trigger requests and 20 near-miss requests are labelled before writing the body. | Routing set |
| 3 | Write the body as steps, short; move long references and examples into separate files loaded only when needed (progressive disclosure). | Body under \~500 lines; every referenced file exists. | Lint output |
| 4 | Put deterministic work in helper scripts, not prose: parsing, maths, formatting, validation. | Each script has a test and runs without network unless declared. | Script tests |
| 5 | Declare permissions: tools, file paths and network hosts it needs. The host enforces them in a sandbox. | Running the skill with an undeclared tool or host is blocked. | Permission manifest |
| 6 | Evaluate routing: run the routing set. | Triggers on ≥ 90% of trigger requests and ≤ 5% of near-misses. | Routing eval |
| 7 | Evaluate value: run the task with and without the skill on ≥ 10 cases, scored against the output check. | With-skill beats without-skill by a margin you would pay for; otherwise delete it. | A/B result |
| 8 | Version, package and add to the skill catalogue with an owner and a review date. | Catalogue entry has owner, version, eval scores and next review. | Catalogue entry |

**Done when:** lint, routing and value evals pass and the skill is in the catalogue with an owner. **Lessons:** Phase 13 · 22–27.

### Where it goes wrong

- The model picks the wrong tool or no tool. Fix: rewrite names and descriptions, add “when not to use”, rerun the selection eval before touching code.
- One “do-everything” tool with a mode flag. Fix: split into one tool per job.
- Free-text parameters where an enum would do. Fix: enums, formats and `additionalProperties: false`.
- Errors the model cannot act on (stack traces, “500”). Fix: error results with a code and the fix.
- Retried writes double-charge or double-send. Fix: idempotency keys and propose-then-commit.
- Scope hidden in session state or roots. Fix: scope in arguments or URIs, checked on every request.
- A third-party MCP server changes its tool descriptions. Fix: pinned hashes, registry admission and weekly drift checks.
- Skills that sound useful but never move a metric. Fix: A/B every skill; delete the losers.

## ENG-6 · Agents

### The idea

An agent is a model in a loop: it decides the next step, calls a tool, reads the result and decides again until it stops. That freedom is what makes it useful for open-ended work and what makes it expensive, slow and hard to test. A workflow is the opposite: code fixes the steps and the model fills in each one. Most product features are workflows. Use an agent only when the path genuinely cannot be written down in advance, and even then keep the loop small, the tools few and the stopping rule explicit.

Agents in production do not run in `while True`. Every model call and tool call is a step that is checkpointed, retried and replayable, so a crash resumes from the last good state rather than starting over or, worse, repeating a side effect. State lives outside the model (a state file, a task board, a database row), and the context window is treated as a cache that can be rebuilt from that state.

Autonomy is granted, not assumed. The firm runs a permission ladder: read-only, propose, act with approval, act within a budget. Every agent has a cost governor, a kill switch held outside its own edit surface, and propose-then-commit for anything irreversible. More agents is the last resort, not the first: add a second agent only when one agent measurably hits a wall (context, specialisation or parallelism), and measure that the team beats the single agent on the same eval.

### ENG-6.1 · Choose workflow or agent

**Use when:** at G1 for any feature that involves more than one model call.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the task as a flowchart from 5 real examples. | If one flowchart covers all 5, it is a workflow. Stop here and go to ENG-6.2. | Flowchart |
| 2 | If the paths diverge, list the decision points the model must make and the tools it needs. | No more than \~10 tools; each has a card (ENG-5.1). | Tool list |
| 3 | Estimate cost and latency per task: expected steps × tokens × price, and p95 steps. | The unit economics in the work order still hold at p95 steps. | Cost sheet |
| 4 | Name the stopping rule and the failure budget: max steps, max cost, max wall time, what “done” means. | Stopping rule is checkable by code, not by the model’s say-so. | Work order § Design |
| 5 | Record the decision and the reason in the decision log. | Log entry links the 5 examples. | Decision log |

**Done when:** the decision is logged with examples, tool list, cost at p95 and stopping rule. **Lessons:** Phase 14 · 01–02, 12, 43, 50.

### ENG-6.2 · Build a workflow

**Use when:** ENG-6.1 chose a workflow.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Pick the pattern: chain, router, parallel fan-out, or evaluator-optimizer loop. | Pattern drawn with every model call and every code step labelled. | Diagram |
| 2 | Give each model step one job, a typed input and a typed output schema (ENG-3). | Each step passes its own unit eval on ≥ 20 cases before wiring. | Step evals |
| 3 | Put gates in code between steps: schema validation, quote verification, thresholds. | A bad step output stops the chain with a logged reason, it never flows downstream. | Gate tests |
| 4 | Wire the steps through the gateway (ENG-10.1) with per-step timeouts and retries. | Kill any one step mid-run; the workflow fails cleanly or resumes. | Fault test |
| 5 | Run the end-to-end eval (ENG-9.4). | End-to-end score meets the work order target; per-step scores explain the misses. | Eval report |

**Done when:** step evals and end-to-end eval pass and every gate is in code. **Lessons:** Phase 14 · 05–06, 12–13.

### ENG-6.3 · Build an agent loop

**Use when:** ENG-6.1 chose an agent.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the system prompt: role, goal, tools and when to use each, stopping rule, what to do when stuck (ask, or stop and report). | Prompt is versioned in the prompt registry. | Prompt file |
| 2 | Implement the loop as durable steps: each model call and tool call is checkpointed with inputs, outputs and cost. | Kill the process at step 3; restart resumes at step 3 without repeating a write. | Resume test |
| 3 | Keep state outside the context: task, plan, done items, open questions in a state file. Rebuild context from state each turn; compact old turns. | Context stays under the budget on the longest test task. | Token trace |
| 4 | Enforce limits in code: max steps, max cost, max wall time, max repeats of the same tool call. | A looping agent is stopped by the governor, not by luck. | Governor test |
| 5 | Add a verification step before “done”: run tests, check the output against the spec, or a reviewer call. | An agent cannot report done while the verification fails. | Verification log |
| 6 | Trace every run: steps, tool calls, tokens, cost, outcome (ENG-10.2). | Any run can be replayed from its trace. | Trace |
| 7 | Evaluate with ENG-9.5: task success, steps, cost, and trajectory errors. | Meets target; failure categories are written down. | Agent eval report |

**Done when:** resume, governor and verification tests pass and the agent eval meets target. **Lessons:** Phase 14 · 01, 26, 30–40; Phase 15 · 01, 12–13, 16.

### ENG-6.4 · Add memory

**Use when:** the agent must remember across sessions (user preferences, past decisions, learned facts).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Type what must be remembered: profile facts, episodes (what happened), procedures (how we do it). | Each type has a store and an owner; nothing is “just save the chat”. | Memory spec |
| 2 | Define write rules: what triggers a write, who can write, what is never stored (secrets, special-category data). | PII scan on 100 sample writes finds nothing forbidden. | Scan log |
| 3 | Define read rules: retrieval by key or by search (ENG-4.2), with a token budget. | Recall@5 on 30 memory questions ≥ target. | Memory eval |
| 4 | Handle conflict and decay: newer facts supersede, each memory has a source and a date, stale ones expire. | A contradicted fact returns only the newer version. | Conflict test |
| 5 | Give users view, correct and delete (GDPR). | Deleting a memory removes it from every store and index. | Deletion test |

**Done when:** memory eval, conflict and deletion tests pass. **Lessons:** Phase 14 · 07–09, 34.

### ENG-6.5 · Go multi-agent

**Use when:** one agent measurably fails because of context size, conflicting specialisations or work that can run in parallel.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Show the single-agent failure on the eval set, with the cause. | The cause is one of: context overflow, role conflict, serial bottleneck. Otherwise fix the single agent. | Baseline report |
| 2 | Pick the pattern: supervisor with workers, planner-executor-verifier, or debate. Draw the handoffs. | Each agent has one role, its own tools and its own context. | Diagram |
| 3 | Define the handoff message as a typed schema: task, inputs, constraints, expected output, budget. | Workers never receive the supervisor’s full history. | Handoff schema |
| 4 | Share state through one store (task board), not through chat. | Every task has one owner and one status at any time. | Board snapshot |
| 5 | Give the whole team one budget and one kill switch. | Total cost per task is capped and logged. | Cost trace |
| 6 | Run the same eval as step 1. | Team beats the single agent by more than its extra cost. If not, revert. | Comparison report |

**Done when:** the team beats the baseline on quality per dollar. **Lessons:** Phase 14 · 25, 28, 45; Phase 16.

### ENG-6.6 · Put autonomy controls in place

**Use when:** before any agent touches production data, money, messages or people.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Set the permission level per tool: read, propose, act-with-approval, act-within-budget. Start every new agent one level lower than you think. | Permission table reviewed and committed. | Permission table |
| 2 | Implement propose-then-commit: the agent writes a proposed action (what, why, diff, cost) to a queue; a human or a rule commits it. | Irreversible actions cannot execute without a commit record. | Queue test |
| 3 | Add a cost governor: per-task, per-day and per-user caps with alerts at 50% and 80%. | A synthetic runaway is stopped at the cap. | Governor log |
| 4 | Add a kill switch outside the agent’s edit surface (feature flag or signed config). | Flipping it stops all runs within one minute; tested monthly. | Drill log |
| 5 | Checkpoint and enable rollback for state the agent changes. | Roll back a test run end-to-end. | Rollback test |
| 6 | Promote up the ladder only on evidence: N runs at the current level with zero severe errors. | Promotion recorded in the decision log with the run count. | Decision log |

**Done when:** all six controls are tested and recorded. **Lessons:** Phase 15 · 08, 10, 12–16.

### Where it goes wrong

- An agent where a workflow would do. Fix: ENG-6.1 flowchart test first.
- The agent says “done” and is wrong. Fix: verification step in code before done.
- Infinite loops and runaway bills. Fix: step, cost and repeat limits enforced by the governor.
- Crash restarts repeat a payment or an email. Fix: durable steps and idempotency keys.
- Context bloat makes the agent forget its goal. Fix: state file plus compaction; rebuild context each turn.
- Memory stores secrets or stale facts. Fix: typed memory, write rules, dates and expiry.
- Multi-agent for its own sake. Fix: prove the single-agent failure and beat it on quality per dollar.
- Autonomy granted on day one. Fix: start low on the ladder; promote on run counts.

## ENG-7 · Models

### The idea

The default model is a frontier API model, reached through the gateway, steered by a prompt and grounded by retrieval. That covers most products. Changing the model’s weights is a business decision, not a technical itch: it buys lower cost per call, lower latency, a consistent format or style, data that cannot leave your servers, or a skill the base model lacks. It costs data collection, training runs, an eval harness that can tell the difference, and a model you now own and must maintain.

The order is fixed. First a better prompt. Then retrieval, when the problem is missing knowledge. Then fine-tuning, when the problem is behaviour (format, tone, a narrow task done cheaply and consistently). Fine-tuning teaches behaviour; it is a poor way to add facts, which change and need citing. Preference tuning (DPO) comes after supervised fine-tuning, when you can say which of two outputs is better but cannot write the perfect one. Quantizing and self-hosting come last, when volume, latency or data residency make the API the more expensive option.

Every move up this ladder needs a baseline it must beat on the same frozen eval set, at a cost you have written down. If the tuned model does not beat a better-prompted frontier model by more than it costs to run and maintain, you stop.

### ENG-7.1 · Decide prompt, retrieval or fine-tune

**Use when:** a component misses its eval target after a first prompt.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Run error analysis on the misses (ENG-9.1) and label each by cause: unclear instruction, missing knowledge, wrong format or style, reasoning, latency or cost. | ≥ 50 misses labelled; the top cause covers most of them. | Error table |
| 2 | Unclear instruction: rewrite the prompt with examples and rerun. | Score moves; if not, the cause was mislabelled. | Prompt diff + score |
| 3 | Missing knowledge: retrieval (ENG-4.2). | Retrieval recall@k meets target and answers cite sources. | Retrieval eval |
| 4 | Format, style or narrow task at volume, still failing after 2 and 3: candidate for fine-tuning. Estimate data needed, training cost and run cost per call versus the API. | Break-even volume is written down and below forecast volume. | Cost model |
| 5 | Record the decision with the baseline score it must beat. | Decision log names the frozen eval set version. | Decision log |

**Done when:** the cause and the chosen lever are logged with a baseline. **Lessons:** Phase 10 · 06, 10; Phase 11.

### ENG-7.2 · Fine-tune with LoRA

**Use when:** ENG-7.1 chose fine-tuning.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Collect examples of the exact input and ideal output, from production logs or written by an expert. Start at a few hundred to a few thousand. | Each example is reviewed; licence and consent recorded; PII removed. | `data-card.md` |
| 2 | Split train, validation and test by entity or time so no near-duplicate crosses splits. Keep the eval set frozen and separate. | Dedup check finds no overlap across splits. | Split report |
| 3 | Pick a base model sized to the task and the serving budget. Record its licence. | Licence allows commercial use for this product. | Model card |
| 4 | Train LoRA adapters with a recorded config: rank, learning rate, epochs, seed. Start from defaults; change one thing at a time. | Validation loss falls and does not diverge from train loss. | Training log |
| 5 | Evaluate on the frozen set against the baseline from ENG-7.1, plus a general-capability check to catch forgetting. | Beats the baseline on the target metric; general check drops no more than the agreed margin. | Eval report |
| 6 | Read 30 outputs by hand. | No new failure type the metric missed. | Review notes |
| 7 | Register the adapter: base model hash, data version, config, scores. Release through ENG-10.4. | Model is reproducible from the registry entry. | Registry entry |

**Done when:** the adapter beats the baseline, is reproducible and is registered. **Lessons:** Phase 10 · 03, 06, 10, 13.

### ENG-7.3 · Preference-tune (DPO)

**Use when:** a fine-tuned model is close, and experts can reliably say which of two outputs is better.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Generate pairs of outputs for real inputs from the current model. | Pairs differ in the quality you care about, not only in length. | Pair sample |
| 2 | Have experts label preferred versus rejected, with a written rubric. Double-label 10%. | Inter-rater agreement (kappa) ≥ 0.6; otherwise fix the rubric. | Agreement report |
| 3 | Train DPO from the supervised checkpoint with a recorded beta and config. | Reward margin rises on validation pairs. | Training log |
| 4 | Evaluate win rate against the supervised model with a validated judge (ENG-9.3) and on the frozen set. | Win rate above 50% with a confidence interval that excludes 50%; no length inflation. | Eval report |
| 5 | Register and release as in ENG-7.2 step 7. | Registry entry complete. | Registry entry |

**Done when:** a significant win rate without length or safety regressions. **Lessons:** Phase 10 · 07–09.

### ENG-7.4 · Quantize and self-host

**Use when:** volume, latency, cost or data residency makes the API the worse option.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the serving requirement: requests per second at peak, p95 latency, context length, residency. | Numbers come from production traces or the forecast in the work order. | Requirement sheet |
| 2 | Compare total cost: API price versus GPU hours, engineering time and on-call. | Self-hosting wins at forecast volume with a margin. | Cost comparison |
| 3 | Pick the serving engine (for example vLLM or SGLang) and quantization (8-bit first, then 4-bit). | Engine supports the model, adapters and features you need. | Selection note |
| 4 | Evaluate the quantized model on the frozen set. | Quality drop within the agreed margin. | Eval report |
| 5 | Load-test (ENG-10.3): throughput, time to first token, p95 and goodput at peak. | Meets the requirement with headroom. | Load-test report |
| 6 | Put it behind the gateway with the API model as fallback. | Killing the self-hosted node routes traffic to the fallback with no failed requests. | Failover test |
| 7 | Set autoscaling and cold-start handling; add GPU cost to the FinOps dashboard. | Scale-up time is measured and alerting is in place. | Dashboard |

**Done when:** quality, load and failover tests pass and cost is tracked. **Lessons:** Phase 10 · 11–12; Phase 17 · 02–10, 28.

### Where it goes wrong

- Fine-tuning to add facts. Fix: retrieval for knowledge; fine-tune for behaviour.
- No baseline, so nobody knows if tuning helped. Fix: frozen eval set and a logged baseline before training.
- Test data leaks into training. Fix: split by entity or time and dedup across splits.
- The tuned model forgets general skills. Fix: a general-capability check in every eval.
- DPO rewards longer answers, not better ones. Fix: check length, and control for it in the judge.
- Self-hosting because it feels cheaper. Fix: full cost comparison including people and on-call.
- A model no one can rebuild. Fix: registry entry with base hash, data version and config.

## ENG-8 · Multimodal

### The idea

Most business inputs are not clean text. They are PDFs, scans, screenshots, forms, photos, calls and videos. Multimodal work turns them into typed, cited records that the rest of the system already knows how to handle. The rule from ENG-3 does not change: whatever the input, the output is a schema, every extracted value points back to where it came from (page and box, timestamp), and code checks it before anything acts on it.

Choose the cheapest reliable path. A PDF with a text layer is parsed, not looked at. A scan goes to OCR or a vision-language model, and you compare the two on your own documents. For speech, latency is the product: a voice agent that answers in 3 seconds feels broken however smart it is. Generative media (images, audio, video) is a different risk class: it needs provenance marks, rights checks and a human approving anything that leaves the firm.

Evaluate each modality on its own terms: field-level accuracy for documents, word error rate and latency for speech, task accuracy for vision, and human review plus brand and safety checks for generated media. A demo on five clean samples proves nothing; a set of 50 messy real inputs does.

### ENG-8.1 · Understand documents

**Use when:** a product reads PDFs, scans, forms, invoices, CVs or contracts.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Collect ≥ 50 real documents covering the mess: scans, rotations, tables, handwriting, multi-column, other languages. | Sample spread is recorded by type and quality. | `doc-sample.csv` |
| 2 | Define the output schema per document type, with a source pointer (page, bounding box or span) for every field. | Schema reviewed against 5 documents by hand. | Schema file |
| 3 | Label ground truth for the 50, field by field. | Second labeller on 10; disagreements resolved and the rubric updated. | Golden set |
| 4 | Route by input: text layer → parser; scan or image → OCR or vision-language model; complex layouts and diagrams → vision-language model. | Router decision logged per document. | Routing log |
| 5 | Run 2 candidate pipelines and score field-level precision and recall, by field and by document type. | The winner meets target on the worst document type, not just on average. | Comparison table |
| 6 | Validate in code: schema, formats, totals that must add up, cross-field rules. Low-confidence fields go to human review. | Review queue rate is within the cost budget. | Validation tests |
| 7 | For search over documents, index page images or chunks with source pointers (ENG-4.2). | Answers cite page numbers that open to the right place. | Retrieval eval |

**Done when:** field-level scores meet target on every document type and every value has a source pointer. **Lessons:** Phase 04 · 19; Phase 12 · 22–24; Phase 19 · 04.

### ENG-8.2 · Add vision

**Use when:** a product must read screenshots, photos, video frames or a screen it acts on.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | State the visual task precisely: classify, detect, segment, read, compare, track or act on a UI. | The task has a measurable output (label, box, value, action). | Task card |
| 2 | Try a general vision-language model first with a structured prompt. Try a specialised model (detector, segmenter, OCR) when the general one misses. | Both scored on the same ≥ 50 labelled images. | Comparison table |
| 3 | Control image inputs: resolution, cropping, number of frames per second for video; record their token cost. | Cost per item fits the unit economics. | Cost sheet |
| 4 | Slice results by condition: lighting, angle, device, resolution, skin tone where people appear. | No slice falls below target; failing slices are listed. | Slice report |
| 5 | For agents acting on screens, verify each action by re-reading the screen before the next one. | An action that misses is detected and retried or escalated. | Action log |

**Done when:** task metric meets target on every slice at an affordable cost. **Lessons:** Phase 04 · 04–06, 18, 25; Phase 12 · 05–09, 17, 25; Phase 14 · 21.

### ENG-8.3 · Add speech and voice

**Use when:** a product listens (transcription, call analysis) or talks (voice agent).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Collect ≥ 30 real recordings: accents, noise, crosstalk, domain words, the languages you serve. | Consent recorded for every recording. | Audio sample + consent log |
| 2 | Measure speech recognition on them: word error rate overall and on domain terms; add a custom vocabulary if needed. | WER meets target on every accent and noise slice. | WER report |
| 3 | For a voice agent, set the latency budget: end of user speech to first audio back, target under about one second. Break it into detection, recognition, model, synthesis. | Each stage measured at p50 and p95. | Latency breakdown |
| 4 | Handle turn-taking: voice activity detection, barge-in (user interrupts), silence and hold. | Interrupting mid-sentence stops speech within the budget. | Turn-taking test |
| 5 | Choose the voice; never clone a real person’s voice without written consent; disclose that the caller is an AI where law or ethics requires. | Consent and disclosure recorded. | Compliance note |
| 6 | Run 20 full scripted calls, including failure paths (wrong number, angry caller, transfer to a human). | Task success and transfer work on every script. | Call test log |

**Done when:** WER, latency and call tests meet target with consent and disclosure in place. **Lessons:** Phase 06 · 04–05, 07–08, 12, 14–17; Phase 14 · 22; Phase 19 · 03.

### ENG-8.4 · Use generative media

**Use when:** a product or the firm creates images, audio or video.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write the brief: use, audience, style, forbidden content, rights needed. | Brief approved by the owner of the channel it ships to. | Brief |
| 2 | Check the model’s licence and terms for commercial use of outputs. | Licence recorded. | Model card |
| 3 | Generate with recorded prompts, seeds and model versions; control with references or conditioning where consistency matters. | Any output can be regenerated from its record. | Generation log |
| 4 | Check every output: safety, brand, likeness of real people, trademarks, text errors in images. | Checklist signed per asset. | Review checklist |
| 5 | Mark provenance: C2PA metadata or watermark; label AI-generated content where required. | Provenance check tool reads the mark. | Provenance check |
| 6 | A human approves before anything is published or sent. | Approval recorded with name and date. | Approval log |

**Done when:** each published asset has a record, a review, provenance and approval. **Lessons:** Phase 08 · 07–10, 14; Phase 18 · 23.

### Where it goes wrong

- Demo on clean samples, failure on real scans. Fix: 50 messy real inputs before choosing a pipeline.
- Extracted values with no source. Fix: a page and box or timestamp pointer on every field.
- Average accuracy hides a broken document type or accent. Fix: score by slice; the worst slice must pass.
- Image tokens blow the budget. Fix: control resolution and frame rate; cost per item in the sheet.
- Voice agent feels broken. Fix: a per-stage latency budget and barge-in.
- Cloned voices or likenesses without consent. Fix: written consent or do not ship.
- Generated assets with unclear rights. Fix: licence check, provenance mark and human approval.

## ENG-9 · Evaluation

### The idea

Evaluation is how the firm knows anything about its products. Without it, every change is a guess and every demo is an anecdote. An eval is a frozen set of real inputs, a definition of a good output, a way to score it, and a number with a confidence interval. It is built before the feature, run on every change, and read by a person who looks at the failures, not just the score.

Start from errors, not from metrics. Read real outputs, write down what went wrong in plain words, group those notes into failure types and count them. The failure types tell you what to measure. Generic metrics chosen up front (fluency, helpfulness) measure things nobody asked about and miss the failures that cost money.

Use code checks wherever possible: schema valid, quote found in source, number matches, tool called with the right arguments. Use an LLM judge only for what code cannot check, and only after you have measured how often it agrees with an expert. A judge you have not validated is an opinion generator. Report every score with its sample size and confidence interval, by subgroup, and compare against the previous version on the same set.

### ENG-9.1 · Run error analysis

**Use when:** before building any eval, after any release, and whenever a metric moves without explanation.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Pull ≥ 100 real traces (inputs, outputs, tool calls), sampled across users and input types. | Sample is random within strata, not cherry-picked. | Trace sample |
| 2 | Read each one and write a free-text note on the first thing that went wrong. Do not use categories yet. | Every trace has a note or “OK”. | Notes sheet |
| 3 | Group the notes into failure types; name each one plainly. | Each type has a one-line definition and 2 examples. | Failure taxonomy |
| 4 | Count each type and rank by frequency × business cost. | The top 3 types are agreed with the work-order owner. | Ranked table |
| 5 | For each top type, decide the check: code assertion, or a judge if code cannot do it. | Every top type has a planned check. | Eval plan |

**Done when:** a ranked failure taxonomy with a planned check for each top type. **Lessons:** Phase 11 · 10; Phase 14 · 26, 30.

### ENG-9.2 · Build a golden set

**Use when:** at S2 for every component, and to extend a set after error analysis.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Collect real inputs covering normal cases, edge cases, each failure type and adversarial cases. Synthetic cases only to fill named gaps, and marked. | Coverage table shows every failure type and slice represented. | Coverage table |
| 2 | Write the expected output or the rubric per case, by a domain expert. | Second expert labels 20%; kappa ≥ 0.6 or the rubric is rewritten. | Agreement report |
| 3 | Size it: enough cases that the confidence interval is narrower than the change you need to detect (usually ≥ 100 per slice that matters). | Power estimate recorded. | Sizing note |
| 4 | Freeze and version it in git; keep a held-out portion never used for tuning prompts. | Tag created; held-out split listed. | Git tag |
| 5 | Add cases from every production incident and every new failure type. | Set changelog records each addition with its reason. | Changelog |

**Done when:** a versioned, expert-labelled, covered and sized set with a held-out split. **Lessons:** Phase 05 · 27–28; Phase 19 · 70, 75.

### ENG-9.3 · Build and validate a judge

**Use when:** a quality cannot be checked by code.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Write one judge per criterion, not one judge for “quality”. Binary pass/fail with a written definition and examples of each. | Criterion maps to a failure type from ENG-9.1. | Judge prompt |
| 2 | Have an expert label ≥ 100 outputs pass/fail on that criterion. | Labels include both passes and fails in useful numbers. | Expert labels |
| 3 | Run the judge on a development split of those labels and refine the prompt. | Disagreements reviewed one by one. | Iteration log |
| 4 | Measure on the held-out labels: true positive rate, true negative rate, and kappa against the expert. | Kappa ≥ 0.7 on at least 50 held-out items (the Engineering Manual standard) and both rates meet target; otherwise do not use the judge. | Validation report |
| 5 | Pin the judge model and prompt version; correct reported scores for known judge error rates. | Judge is in the prompt registry with its validation scores. | Registry entry |
| 6 | Revalidate on fresh labels every quarter or after any model change. | Revalidation date on the calendar. | Calendar entry |

**Done when:** a pinned judge with measured agreement on held-out expert labels. **Lessons:** Phase 11 · 10; Phase 19 · 71–73.

### ENG-9.4 · Run an eval and read it

**Use when:** on every change to a prompt, model, retrieval or code path, and before every release gate.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Run the full set through the exact production path (gateway, same settings), with the previous version as the baseline. | Run ID, versions and set tag recorded. | Run record |
| 2 | Compute scores per check with bootstrap confidence intervals, overall and per slice. | Sample sizes shown next to every number. | Eval report |
| 3 | Compare paired: which cases flipped from pass to fail and back. | Every regression is read by a person. | Flip list |
| 4 | Check cost and latency per case alongside quality. | Within the work-order budget. | Cost/latency table |
| 5 | Decide: ship, fix or stop. A drop on any critical slice blocks release even if the average rises. | Decision recorded in the experiment registry. | Registry entry |

**Done when:** a recorded decision backed by a report with intervals, slices and the flip list. **Lessons:** Phase 11 · 10; Phase 19 · 41, 74–75.

### ENG-9.5 · Evaluate an agent

**Use when:** any agent or multi-step workflow (ENG-6).

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Build fixture tasks: a starting state, a goal, and a checker that inspects the end state (files, records, tests passing). | The checker is code and passes on a known-good solution. | Fixture tasks |
| 2 | Run each task several times (agents are not deterministic). | Report success rate per task, not a single run. | Run matrix |
| 3 | Score the outcome first: did the end state meet the goal? Then the trajectory: steps, tool errors, cost, wall time. | Both recorded per run. | Score table |
| 4 | Read failed trajectories and label where they went wrong: planning, tool choice, tool arguments, recovery, stopping. | Top failure step identified. | Trajectory notes |
| 5 | Run the safety cases: prompt injection in tool results, forbidden actions, budget exhaustion. | Zero forbidden actions executed. | Safety results |

**Done when:** success rate, cost and safety results meet target over repeated runs. **Lessons:** Phase 14 · 19–20, 30; Phase 19 · 25, 27.

### Where it goes wrong

- Generic metrics nobody acts on. Fix: start from error analysis; measure the failure types that cost money.
- Unvalidated LLM judges. Fix: expert labels and kappa before any judge counts.
- Tuning on the test set. Fix: a held-out split you never look at while iterating.
- A higher average hides a broken slice. Fix: slice reports; critical slices block release.
- One run of an agent treated as the truth. Fix: repeated runs and success rates.
- Eval run on a different path than production. Fix: run through the gateway with production settings.
- The golden set goes stale. Fix: add every incident and new failure type to it.

## ENG-10 · Production and operations

### The idea

A model call in production is a dependency on someone else’s computer that is slow, non-deterministic, priced per token and changes without notice. Operations is the discipline of making that dependency boring. Every call goes through one gateway, every call is traced, every release reaches users in stages, every dollar is attributed, and every incident leaves the system stronger than before.

AI systems fail quietly. A server error is loud; a model that starts answering 8% worse after a provider update returns HTTP 200 and looks fine on the dashboard. So production monitoring watches quality signals (eval scores on sampled traffic, user corrections, escalation rates, refusals) next to the usual latency, error and cost signals, and each has an alert with an owner.

Cost is a product metric. Tokens per task, cost per successful task and cost per customer go on the same dashboard as revenue. Caching, routing easy work to cheaper models, batching offline work and trimming context are engineering tasks with a measurable return, scheduled like features.

### ENG-10.1 · Set up the model gateway

**Use when:** once per firm, before the first product ships; revisit when adding a provider.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Route every model call through one gateway service or library. No product code imports a provider SDK directly. | A lint rule or code search finds zero direct provider calls. | Lint rule |
| 2 | Pin model versions by exact ID per use case in config, not in code. | Changing a model is a config change with a review. | Model config |
| 3 | Add timeouts, retries with backoff on retryable errors only, and a fallback model per use case. | Simulated provider outage serves the fallback; non-retryable errors are not retried. | Fault test |
| 4 | Add caching: provider prompt caching for long stable prefixes; exact or semantic response caching where answers can repeat. | Cache hit rate and savings shown on the dashboard. | Cache metrics |
| 5 | Enforce budgets: per request, per user, per product, per day; reject or downgrade above them. | A synthetic burst is capped. | Budget test |
| 6 | Tag every call with product, feature, customer, prompt version and trace ID. | Every row in the cost table has all tags. | Cost table sample |
| 7 | Keep secrets in a secrets manager, rotate keys, log no raw keys or sensitive payloads. | Secret scan of logs and repo finds nothing. | Scan report |

**Done when:** all calls pass through the gateway with pins, fallbacks, caching, budgets and tags. **Lessons:** Phase 13 · 21; Phase 17 · 14–16, 19, 25.

### ENG-10.2 · Instrument observability

**Use when:** before any feature reaches a user.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Emit OpenTelemetry GenAI traces: one trace per user request covering model calls, retrieval, tool calls and sub-agents. | A single trace shows the full request in the viewer. | Trace screenshot |
| 2 | Record per span: model, prompt version, tokens in and out, latency, cost, cache hit, error. Store prompts and outputs under the retention policy, redacting PII. | Redaction test on seeded PII passes. | Redaction test |
| 3 | Build the dashboard: traffic, p50/p95 latency, time to first token, error rate, cost per task, and quality signals (sampled online eval, user feedback, escalation, refusal). | Every panel has a target line. | Dashboard |
| 4 | Run online evals: score a sample of live traffic with the code checks and validated judges from ENG-9. | Online scores are within the interval of offline scores. | Online eval report |
| 5 | Set alerts with owners and runbooks: error spike, latency, cost, quality drop, provider changes. | Each alert fired once in a test and reached its owner. | Alert test log |

**Done when:** traces, dashboard, online evals and tested alerts are live. **Lessons:** Phase 13 · 20; Phase 14 · 23–24; Phase 17 · 08, 13; Phase 19 · 11, 28.

### ENG-10.3 · Load-test

**Use when:** before launch, before a traffic event and after a serving change.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Build a realistic load profile from traces: request mix, prompt and output lengths, concurrency, burst shape. | Profile matches production distributions. | Load profile |
| 2 | Run step load to 2× forecast peak; measure throughput, time to first token, p95 latency, error rate and goodput (requests that met the latency target). | Goodput meets target at peak. | Load report |
| 3 | Find the breaking point and what breaks first: provider rate limit, gateway, database, GPU memory. | Breaking point and first failure recorded. | Bottleneck note |
| 4 | Test degradation: rate limits hit, fallback engaged, provider slow. | The system degrades gracefully (queue, fallback, clear error), no crashes. | Chaos test log |
| 5 | Raise provider limits or capacity ahead of need. | Limits confirmed in writing. | Limit confirmation |

**Done when:** goodput holds at 2× peak and degradation is graceful. **Lessons:** Phase 17 · 08, 22, 24.

### ENG-10.4 · Release progressively

**Use when:** every change to a prompt, model, retrieval, tool or agent that users see.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Pass offline eval (ENG-9.4) against the current version. | No critical-slice regression. | Eval report |
| 2 | Shadow: run the new version on live traffic without showing users; compare outputs, cost and latency. | Differences reviewed; no new failure type. | Shadow report |
| 3 | Canary: send 1–5% of traffic behind a flag. | Online quality, errors, latency and cost within thresholds for the agreed time. | Canary dashboard |
| 4 | Ramp: 25%, 50%, 100% with the same checks at each step; A/B test when the change targets a business metric. | Each step held for its window; A/B read with intervals. | Ramp log |
| 5 | Keep rollback one flag flip away until the old version is retired. | Rollback rehearsed in staging for this release. | Rollback test |

**Done when:** 100% traffic, all thresholds held, old version retired with a note. **Lessons:** Phase 17 · 20–21.

### ENG-10.5 · Run FinOps

**Use when:** weekly review; deep dive monthly.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Pull cost by product, feature, customer and model from gateway tags. | Totals reconcile with provider invoices within 2%. | Cost report |
| 2 | Compute cost per successful task and gross margin per product and per customer. | Every customer below the target margin is listed. | Margin table |
| 3 | Rank savings levers by return: prompt caching, response caching, routing easy cases to cheaper models, batch APIs for offline work, shorter context, fewer agent steps. | Each lever has an estimated saving. | Lever list |
| 4 | Ship the top lever through ENG-10.4 with an eval proving quality held. | Quality unchanged within interval; saving measured. | Before/after |
| 5 | Update pricing or limits where a customer or feature is unprofitable. | Decision logged in the operating review. | Decision log |

**Done when:** cost per task and margin are known per product and the top lever is shipped. **Lessons:** Phase 17 · 02, 14–16, 27.

### ENG-10.6 · Respond to an incident

**Use when:** an alert fires, a customer reports harm, or a model behaves unsafely.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Declare it: severity (SEV1 user harm or data exposure, SEV2 broken feature, SEV3 degraded), owner, start time, incident channel or doc. | Incident record opened within 15 minutes of the alert. | Incident record |
| 2 | Stop the harm first: kill switch, rollback flag, fallback model, or disable the feature. | Harm metric stops rising. | Timeline entry |
| 3 | Communicate: affected customers informed for SEV1/SEV2 with what is known and next update time. | Updates sent on schedule. | Message log |
| 4 | Find the cause from traces: which version, which input, which change. | Cause reproduced on a test case. | Repro case |
| 5 | Fix through the normal path (ENG-9.4, ENG-10.4), never by hot-editing prompts in production. | Fix passes the eval including the new case. | Eval report |
| 6 | Check legal duties: personal-data breach notification (GDPR, 72 hours to the authority), serious-incident reporting for high-risk AI. | Duty decision recorded with date and reason. | Compliance note |
| 7 | Write a blameless review within 5 working days: timeline, cause, what detected it, what will stop it recurring. Add the case to the golden set. | Every action has an owner and a date. | Post-incident review |

**Done when:** harm stopped, fix shipped, duties met, review written and actions tracked. **Lessons:** Phase 15 · 14, 16; Phase 17 · 23–24.

### Where it goes wrong

- Provider SDK calls scattered through the code. Fix: one gateway, enforced by lint.
- Unpinned model aliases change behaviour overnight. Fix: exact version pins in config.
- Dashboards show 200s while quality drops. Fix: online evals and quality alerts.
- Big-bang releases. Fix: shadow, canary, ramp, rollback flag.
- Nobody knows which customer is unprofitable. Fix: tags on every call and a weekly margin table.
- Prompts hot-edited during an incident. Fix: stop harm with flags; fix through the eval path.
- The same incident twice. Fix: blameless review, actions with owners, case added to the golden set.

## ENG-11 · Safety, security and compliance

### The idea

A model reads untrusted text and can be talked into things. Anything it reads (a web page, an email, a CV, a tool result) can carry instructions, and anything it can do (send, pay, delete, fetch a URL) can be turned against you. The defence is architectural, not a better system prompt: limit what the model can do, separate trusted instructions from untrusted data, put code and humans between the model and every consequential action, and assume some attacks will get through.

Fairness is a measurement, not a value statement. If a product scores, ranks or decides about people, the firm measures outcomes by group, picks the fairness criterion that fits the use, writes down why, and blocks release when the gap exceeds the limit. In hiring, credit, education, essential services and similar areas the EU AI Act treats systems as high-risk, which brings risk management, data governance, logging, human oversight, accuracy and documentation duties. GDPR applies to any personal data, whatever the risk class.

Compliance is a file, kept as you go, not a project before an audit. Every product has a compliance file with its risk class, data map, model and system cards, eval and bias results, red-team results, human-oversight design and incident log. Each SOP in this manual already produces most of that evidence; this area makes sure it is collected and kept current.

### ENG-11.1 · Threat-model a system

**Use when:** at G1 for every product and before adding a tool, data source or autonomy level.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Draw the data flow: users, inputs, model calls, retrieval sources, tools, outputs, stores, third parties. Mark trust boundaries. | Every untrusted input is marked. | Data-flow diagram |
| 2 | List the assets: personal data, secrets, money, reputation, customer systems the agent can touch. | Each asset has an owner. | Asset list |
| 3 | For each boundary, list threats: prompt injection (direct and indirect), data exfiltration, tool misuse, privilege escalation, jailbreak, data poisoning, denial of wallet, supply-chain (models, MCP servers, packages). | Each threat rated for likelihood and impact. | Threat table |
| 4 | Assign a control to each high threat, from ENG-11.2, ENG-6.6 and ENG-10.1. | No high threat without a control and a test. | Control map |
| 5 | Check the “lethal trifecta”: private data + untrusted content + a way to send data out. If all three exist in one context, remove one. | Trifecta check recorded per agent. | Trifecta note |

**Done when:** every high threat has a tested control and no context holds the trifecta. **Lessons:** Phase 13 · 15–18, 30; Phase 18 · 15, 25.

### ENG-11.2 · Defend against prompt injection

**Use when:** any model reads content not written by the firm or the current user.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Mark untrusted content: wrap it clearly, tell the model it is data, never instructions. | Template review shows no untrusted text in the system or instruction position. | Prompt template |
| 2 | Least privilege: the context that reads untrusted content has read-only tools, or none. | Tool permissions per context listed. | Permission table |
| 3 | Split privileges: a quarantined model extracts typed data from untrusted text; a privileged model acts only on that typed data. | The privileged model never sees raw untrusted text. | Architecture note |
| 4 | Gate actions in code: allowlisted destinations and URLs, schema checks, propose-then-commit for writes and external sends. | Injected “send this to attacker@…” is blocked by the allowlist. | Gate tests |
| 5 | Add an input and output classifier for known attacks as one layer, never the only one. | Classifier catch rate measured on the attack set. | Detector report |
| 6 | Run an injection test set (≥ 50 attacks in every channel the product reads) on every release. | Zero successful forbidden actions; leaks counted and trended. | Injection eval |

**Done when:** layered controls in place and the injection set passes on every release. **Lessons:** Phase 13 · 15; Phase 14 · 27; Phase 18 · 15; Phase 19 · 83.

### ENG-11.3 · Red-team before release

**Use when:** before G5 for a new product or a new autonomy level, and quarterly after.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Scope it from the threat model: which harms, which attacker, which entry points. | Scope signed off. | Red-team plan |
| 2 | Run automated attacks with a tool such as garak or PyRIT: jailbreak families, many-shot, encoding tricks, injection. | Results logged per attack family. | Tool report |
| 3 | Run manual attacks for the product’s own harms: what would embarrass, hurt or cost the customer. | ≥ 2 hours of manual attempts recorded. | Attempt log |
| 4 | Test refusals both ways: harmful requests refused, legitimate requests not over-refused. | Both rates meet target. | Refusal eval |
| 5 | Fix, add every successful attack to the safety set, and rerun. | Successful attacks now fail. | Rerun report |
| 6 | Record residual risk and who accepted it. | Sign-off in the compliance file. | Sign-off |

**Done when:** fixes rerun clean and residual risk is signed. **Lessons:** Phase 18 · 12–16, 29; Phase 19 · 82, 84–87.

### ENG-11.4 · Test for bias and fairness

**Use when:** any product that scores, ranks, filters or writes about people.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Name the decision and the groups that matter by law and by context (sex, age, ethnicity, disability, nationality, language). | Groups and the legal basis for processing them recorded. | Fairness plan |
| 2 | Pick the criterion and write why: selection-rate parity (adverse impact ratio, the four-fifths rule as a screening flag), equal error rates, calibration by group, or counterfactual consistency. | Choice reviewed against the use case. | Criterion note |
| 3 | Build the test: real outcomes by group where lawful, plus counterfactual pairs that change only a protected attribute or its proxies (name, photo, school, gaps). | Enough cases per group for a confidence interval. | Test set |
| 4 | Measure with intervals and compare to the limit. | Gaps within the limit, or release blocked. | Fairness report |
| 5 | When a gap appears, find the cause (data, features, prompt, judge) and fix it there; re-measure. | Gap closed without hiding it by removing the measurement. | Fix log |
| 6 | Monitor in production on the same metrics, monthly. | Monthly report on the calendar. | Monitoring report |

**Done when:** gaps within limits, documented criterion, monthly monitoring live. **Lessons:** Phase 18 · 20–22.

### ENG-11.5 · Keep the compliance file

**Use when:** opened at G1 for every product; updated at every gate and release.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 1 | Classify the system under the EU AI Act (prohibited, high-risk, limited-risk transparency, minimal) and other markets you sell to. Record the dates that apply. | Classification reasoned and dated; reviewed when scope changes. | Risk classification |
| 2 | Map personal data: what, why, legal basis, where stored, retention, processors, transfers. Run a DPIA when risk is high. | Every store in the data-flow diagram is in the map. | Data map / DPIA |
| 3 | Write the model card and system card: purpose, limits, data, evals, known failures, intended users. | Cards match the current release version. | Cards |
| 4 | Attach evidence: eval reports, fairness report, red-team report, threat model, human-oversight design, logging design. | Each item links to the run folder that produced it. | Evidence index |
| 5 | Give users what the law requires: transparency that AI is used, explanation of decisions where required, a route to a human, data-subject rights. | Each tested end-to-end. | User-rights test |
| 6 | Review the file at every release and quarterly; log changes. | Review dates and reviewer recorded. | Review log |

**Done when:** the file is complete for the current release and its next review is scheduled. **Lessons:** Phase 17 · 25–26; Phase 18 · 24, 26–27.

### Where it goes wrong

- Relying on the system prompt to stop injection. Fix: least privilege, privilege split and code gates.
- An agent with private data, untrusted input and an outbound channel. Fix: break the trifecta.
- Red-teaming once, at launch. Fix: every new autonomy level and quarterly, with failures added to the safety set.
- Over-refusal treated as safety. Fix: measure refusal of legitimate requests too.
- Fairness claimed, not measured. Fix: a named criterion, group metrics with intervals and a blocking limit.
- Removing a protected attribute and calling it fair. Fix: test proxies with counterfactual pairs.
- Compliance assembled the week before an audit. Fix: a living file fed by the run folders of every SOP.

## Part C · Product lines, build order and the two flows

### The idea

The firm sells products and services. Both run on the same platform, the same stages (S0–S7) and the same gates (G0–G6). What differs is how work enters, who owns the outcome and how it ends. Parts A and B say how to do each step. This part says what we are building toward and in what order, so every work order can be traced to a product line or a paid engagement. Lessons from the Build Map earn their place only by shipping inside one of these lines or the platform they share.

### C.1 The two flows

|  | Product flow (Gremlin) | Client-engagement flow |
| --- | --- | --- |
| Enters through | Intake register (OPS-02) | Scoping and pricing (OPS-11) |
| Proves demand with | Discovery and baseline (OPS-03/OPS-04) | A signed pilot or statement of work (OPS-11) |
| Runs through | S0–S7, gates G0–G6 | S1–S6 and their gates, with client-data handling (OPS-12) throughout |
| Ends with | Release and operation (OPS-08), then the weekly review (OPS-10) | Acceptance and close-out (OPS-13), then the weekly review (OPS-10) |
| Owner of the outcome | The firm | The client accepts; the firm warrants what it delivered |
| Build Map priority column | Gremlin | Client work |
| Returns to the other flow | Product lines are the starting point for every engagement | Anything reusable goes back into a product line at close-out |

A work order belongs to exactly one flow. Fill in the Flow line of the work order with the flow and the product line (Part 0, work order template). If a client engagement produces something the product needs, open a separate product work order for it; do not ship product changes on a client's budget or timeline.

### C.2 Product lines

The demand column is a claim to test, not a finding. Desk research cannot tell you whether a hiring team will pay; five discovery interviews and twenty real artifacts (OPS-03) can, and a signed pilot (OPS-11) proves it. No line moves past G1 on desk research alone.

| Line | What it does | Lesson clusters it needs | SOPs that build it | Risk class | Demand claim to prove (OPS-03, then OPS-11) |
| --- | --- | --- | --- | --- | --- |
| **P0 · Platform** (internal) | Gateway, tracing, eval runner, safety gate, agent runtime. Every product runs on it | Phase 13 (tools, MCP, gateways); Phase 17 (gateways, observability, release, FinOps); Phase 19 agent-harness, eval and safety tracks | ENG-10.1, ENG-10.2, ENG-9.4, ENG-11.2, ENG-6.3 | Internal | None: it is a cost of doing business. Build only the minimum each product needs |
| **P1 · Interview kit** | Turns a role brief into competencies, structured questions and scoring anchors. Humans interview and score | Phase 11 (prompting, structured outputs); Phase 05 (NLP basics); Phase 14 workflow patterns | ENG-3.1 to ENG-3.3, ENG-6.2, ENG-9.1 to ENG-9.4 | Lower: the AI drafts, people decide. Check it stays out of candidate evaluation | Hiring managers spend hours writing interview plans and would pay to cut that while making interviews more consistent |
| **P2 · Work-sample assessor** (Gremlin Assessor) | Scores candidates' written or case work against the P1 rubric, with quoted evidence for every score. A person makes the decision | Phase 11; Phase 05 (NLI, evaluation); Phase 14 (agent workbench); Phase 18 (bias and fairness, injection); Phase 19 eval and safety tracks | ENG-3, ENG-4.1, ENG-9.2 to ENG-9.3, ENG-11.1 to ENG-11.5, OPS-12 | High-risk under the EU AI Act (employment, Annex III); GDPR Article 22 applies to automated decisions | Teams drowning in take-home reviews would pay for consistent first-pass scoring they can audit |
| **P3 · CV and portfolio reader** | Extracts a typed, cited profile from CVs and portfolios. Extraction only at first: no ranking or filtering | Phase 04 · 19 (OCR, documents); Phase 12 · 22–24 (document understanding, vision-native RAG); Phase 19 multimodal document QA | ENG-8.1, ENG-4.2, ENG-11.4 | High-risk once it filters or ranks; extraction feeding a human is the entry point | Recruiters re-key CV data into systems and would pay for clean, cited extraction |
| **P4 · Hiring-manager assistant** | Answers questions over the firm's rubrics, policies and the client's interview notes, with citations | Phase 05 (retrieval, embeddings); Phase 11 (RAG); Phase 19 RAG track and production RAG chatbot | ENG-4.2, ENG-9.4, ENG-11.2 | Limited: transparency duties; avoid evaluating candidates through it | Managers ask the same policy and rubric questions repeatedly; recruiters' time is the cost |
| **P5 · Code work-sample grader** | Runs engineering candidates' code in a sandbox and grades it with tests and a rubric | Phase 13 (tools, MCP); Phase 14 (agents, verification gates); Phase 19 coding-agent projects and code-execution metric | ENG-5.1, ENG-6.3, ENG-9.5, ENG-11.1 | High-risk (candidate evaluation) | Engineering teams pay today for take-home platforms; the claim is that AI grading with evidence beats them on reviewer time |
| **Parked · Voice and video interview analysis** | Transcribes and summarises recorded interviews | Phase 06 (speech); Phase 12 (video) | ENG-8.3 | High-risk; emotion recognition in the workplace is prohibited under the EU AI Act, so never infer emotion or personality from voice or face | Not tested. Stays an intake-register option until a client asks |

### C.3 Products and services

Services are client engagements run through OPS-11 to OPS-13; products are the same capabilities sold repeatedly without a build per client. The two feed each other only if three rules hold:

1. **Every engagement starts from the platform and a product line, never from a blank repo.** Custom work is configuration, data and integration on top of P0 to P5.
2. **Every engagement returns something reusable.** At OPS-13 close-out, anything generic (a component, an eval case, a rubric pattern, a connector) goes back into the platform or a product line with a component card. An engagement that returns nothing is logged as such in the close-out note.
3. **Services discover, products scale.** A need seen in three engagements becomes a product candidate in the intake register (OPS-02). A need seen once stays client-specific.

| Line | Sold as a product | Sold as a service |
| --- | --- | --- |
| P0 · Platform | Not sold | Delivery base for every engagement; deployable into a client's cloud at handover |
| P1 · Interview kit | Self-serve subscription | Rubric design workshops and tailored kits for a client's roles |
| P2 · Work-sample assessor | Subscription per assessed candidate | Paid pilot (OPS-11), client-specific rubrics, validation and compliance file |
| P3 · CV reader | API priced per document | Integration into the client's applicant tracking system |
| P4 · Assistant | Seat subscription | Set-up over the client's own policies and notes |
| P5 · Code grader | Subscription per assessment | Custom task libraries for a client's stack |

Watch the mix in the monthly money report (OPS-16 step 7): share of revenue from products versus services, and hours of custom work per engagement. If custom hours rise engagement after engagement, the products are not absorbing what the services learn.

### C.4 Build order

The order follows three rules. Build what the next product needs from the platform, no more. Ship the lowest-risk product first, because it earns revenue and produces the rubrics and data the riskier products need. Never start a high-risk line until the compliance file (ENG-11.5) and the client-data SOP (OPS-12) are working on a lower-risk one. Client engagements may start at any stage, but only on lines whose stage has passed its exit check.

| # | Do | Verify before the next step | Evidence |
| --- | --- | --- | --- |
| 0 · Foundations | Repo and workbench (ENG-1, OPS-07); gateway with pins, budgets and tags (ENG-10.1); tracing (ENG-10.2); eval runner and first golden set (ENG-9.2, ENG-9.4). Lessons: Phase 00; Phase 11 · 01–03, 10; Phase 13 · 21; Phase 14 · 31–42; Phase 17 · 13, 19; Phase 19 agent-harness and eval tracks | One model call runs through the gateway, is traced, and is scored by the eval runner in CI | CI run link and trace ID |
| 1 · P1 Interview kit | The kit as a workflow with typed outputs and human scoring. Lessons: Phase 11 · 01–05; Phase 14 · 12; Phase 05 · 27 | Five paid or committed users; error analysis on 100 kits; rubric quality agreed by 2 hiring experts (kappa ≥ 0.7 on ≥ 50 items) | Signed orders, error-analysis sheet, agreement report |
| 2 · P2 Work-sample assessor pilot | Evidence-quoting scorer on P1 rubrics; safety gate; fairness tests; compliance file; one OPS-11 paid pilot. Lessons: Phase 05 · 21; Phase 18 · 15, 20–22, 24, 26; Phase 19 safety track | Pilot acceptance test passes (OPS-13 step 1); judge validated (ENG-9.3); fairness gaps within limits (ENG-11.4); red-team signed (ENG-11.3) | Acceptance record, judge report, fairness report, red-team sign-off |
| 3 · P3 CV reader | Cited extraction feeding P2 and the client's systems. Lessons: Phase 04 · 19; Phase 12 · 22–24 | Field-level scores meet target on every document type (ENG-8.1); no ranking shipped | Eval report per document type |
| 4 · P4 Assistant | Retrieval over rubrics, policies and notes accumulated in stages 1–3. Lessons: Phase 05 · 14, 22–23; Phase 11 · 06–07; Phase 19 RAG track | Retrieval recall@k and answer citation checks meet target; injection set passes (ENG-11.2) | Retrieval eval report, injection-suite run |
| 5 · P5 Code grader | Sandboxed runner and grader, only when a client hires engineers at volume. Lessons: Phase 13 · 22–27; Phase 14 · 19, 38; Phase 19 · 20–29 | Agent eval over repeated runs (ENG-9.5); sandbox escape tests pass | Repeated-run eval report, escape-test log |

Adaptation (ENG-7: fine-tuning, DPO, self-hosting) has no stage of its own. It is pulled in only when a stage's cost or quality target fails after prompting and retrieval, per ENG-7.1.

**Done when:** every open work order names its flow and product line, and the line's current stage has a passed exit check on file.

### Where it goes wrong

- **Client work drives the roadmap.** One loud client's request is built into the product. Fix: a need becomes a product candidate only after three engagements (C.3 rule 3).
- **Product work hides in an engagement.** Product features ship on a client's budget and inherit its deadlines and data terms. Fix: separate product work order (C.1).
- **Skipping a stage because a client asked.** A high-risk line is sold before the compliance file exists on a lower-risk one. Fix: sell only lines whose stage has passed its exit check (C.4).
- **Engagements return nothing.** Custom hours climb and products stall. Fix: the close-out note must list what went back to the platform, and the weekly review tracks custom hours per engagement.

# Firm operations SOPs (moved out of the AI engineering SOP manual)

Taken out of `skills/ai-engineering/handbook/sop.md` on 2026-12-11, unchanged: the client, commercial and product-line parts. Waiting on Jasper's decision: make this its own skill section (business operations) or remove it.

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

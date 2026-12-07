<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 10 · Playbooks: how to build the 13 most common AI products

*Find your project in the table, then follow its card. Each card gives: what it is, the layers it needs (Part 8), the starting stack, the number to measure, a first-week plan, and the trap that sinks most attempts. The cards assume the method from Part 1 and the loop from Part 5; they tell you where to start, not everything to do.*

**Prince's note.** Most "new" AI products are one of a handful of shapes. Applied LLMs found that teams building yet another generic docs chatbot or text-to-SQL tool mostly wasted the effort: the winners go **narrow and deep** on one user's job. Use the card for the shape; spend your creativity on the job.

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Playbook / card** | A starting recipe for one kind of product | Saves you designing from zero |
| **Triage** | Sorting incoming items by type and urgency, and sending them to the right place | One of the most valuable, safest AI jobs |
| **Extraction** | Pulling specific fields out of documents into a table | Checkable by code, so it can be very reliable |
| **Text-to-SQL** | Turning a question in plain words into a database query | Easy demo, hard to make trustworthy |
| **Voice-to-voice latency** | The time from the user stopping speaking to hearing the reply | Over about a second feels broken in conversation |
| **Human-in-the-loop (HITL)** | A person reviews or approves some outputs before they take effect | Lets you ship before the model is perfect |

---

## Pick your card

| You want to… | Card | Core technique |
|---|---|---|
| Answer questions from documents, with sources | 1 · Document Q&A | Retrieval + cited answers (RAG) |
| Turn documents into structured data | 2 · Extraction | Structured output + code checks |
| Sort, tag and route tickets, emails, leads | 3 · Triage and classification | LLM or small classifier |
| Help customers and take simple actions | 4 · Support assistant | Workflow + retrieval + approved tools |
| Have AI carry out multi-step tasks with tools | 5 · Task agent | One agent, budgets, sandbox |
| Let people ask questions of their data | 6 · Analytics assistant (text-to-SQL) | Semantic layer + checked queries |
| Produce summaries, reports, drafts | 7 · Summaries and reports | Structured generation + fact checks |
| Help users find things | 8 · Search | Hybrid search + reranking |
| Suggest items to users | 9 · Recommendations | Retrieve + rank |
| Predict an outcome from tabular data | 10 · Tabular prediction | Gradient boosting |
| Forecast numbers over time | 11 · Forecasting | Seasonal baseline + lag features |
| Understand images or video | 12 · Vision | Fine-tuned pretrained model |
| Transcribe or talk by voice | 13 · Speech and voice | Speech model + LLM + streaming |

---

### 1 · Document Q&A (RAG)
- **Is:** a user asks a question; the system finds passages in your documents and answers with citations.
- **Layers:** L1 · L2 (tenant filter!) · L3 workflow · **L4** · L5 · **L7** · P1–P4.
- **Start (S–M):** parse → chunks of 256–512 tokens with headings → hybrid search (BM25 + embeddings) in Postgres/pgvector → rerank → answer with verbatim quotes → quote check in code → abstain if no support.
- **Measure:** retrieval recall@5 **first**, then correct/all and confident-wrong/all; citation validity.
- **Week 1:** 50 real questions with the passage that answers each; measure keyword-only recall; build the skeleton end to end.
- **Trap:** tuning the prompt while search can't find the right passage. Fix retrieval first *(Jason Liu)*. For a small, stable document set on an API, try putting it all in the prompt before building retrieval *(Anthropic)*.
- **Details:** Part 3, Blocks 1–7.

### 2 · Extraction (documents → table)
- **Is:** invoices, contracts, forms, reports → named fields in a database.
- **Layers:** L4 (ingest/OCR) · L5 · **L7** · P3.
- **Start:** good parsing (layout-aware; OCR for scans) → one model call per document or section with a strict schema → each field with a quote and page → code checks (types, totals add up, dates valid, value appears in the quote) → low-confidence items to a person.
- **Measure:** per-field accuracy on 100+ hand-labelled documents; straight-through rate (share needing no human touch); errors that passed the checks.
- **Week 1:** hand-label 30 documents; measure per-field accuracy; find the 3 hardest fields.
- **Trap:** measuring by document instead of by field; one bad field type hides inside a good average. Weak parsing (tables flattened into text) causes most errors.

### 3 · Triage and classification
- **Is:** label incoming items (type, urgency, team, sentiment) and route them.
- **Layers:** L3 routing · L5 · L7 (allowed labels only) · P2–P3.
- **Start:** a written label guide with examples → LLM with the guide and 5–10 examples per label → structured output with a confidence reason → "unsure" goes to a person. At high volume: use the LLM's labels (checked by people) to train a small classifier (Part 9).
- **Measure:** per-class precision and recall; the confusion matrix; cost and latency per item.
- **Week 1:** 200 labelled real items; measure agreement **between two people** first. That's your ceiling.
- **Trap:** fuzzy label definitions. If people disagree 20% of the time, no model will do better.

### 4 · Support assistant
- **Is:** answers customer questions from policies and account data; does simple actions (refunds, changes) with approval.
- **Layers:** all of L1–L8, P1–P4. See the traced request in Part 8.
- **Start:** a **workflow**, not an agent: route by intent → retrieve policy + this customer's data → answer with quotes → actions as tools behind code rules or a person → hand-off to a human with the conversation summary.
- **Measure:** resolution rate **verified by the outcome** (no repeat contact in 7 days), wrong-policy answers, escalation rate, customer satisfaction; then A/B against the current process.
- **Week 1:** read 100 real tickets; group them; pick the top 3 intents that are safe to automate.
- **Trap:** launching to everyone without an A/B test. One LLM support bot was pulled after an A/B test showed 12× the losses *(Eugene Yan)*.

### 5 · Task agent (multi-step work with tools)
- **Is:** the system decides its own steps: research, operations tasks, coding, filling in systems.
- **Layers:** **L3 agent** · L5 · **L6 sandbox** · L7 · P1 (tool allow-list), P2 (trace every step).
- **Start:** one agent; a small set of well-designed tools; a step budget (e.g. 10–20 steps) and a cost budget; read tools free, write tools approved; state saved after every step if it runs long (durable execution).
- **Measure:** task success on 30–50 realistic tasks **checked by code against the real end state**; steps and cost per task; unsafe actions attempted.
- **Week 1:** write the 30 tasks and how to check each; try a plain workflow first; use an agent only for the tasks the workflow can't do.
- **Trap:** trusting the agent's claim that it succeeded. Re-check the real state after every write *(AIEFS agent-failure-modes)*. Multi-agent only with a paired test showing it's worth ~15× tokens (Part 8).

### 6 · Analytics assistant (text-to-SQL)
- **Is:** "What were sales in Q3 by region?" → a query → a table or chart.
- **Layers:** L4 (schema, metric definitions) · L5 · **L7** · P1 (read-only access).
- **Start:** a **semantic layer**: named, approved metrics and joins ("revenue = …") the model picks from, instead of writing raw SQL over hundreds of tables; read-only database user; row limits; show the query and the definition used.
- **Measure:** execution accuracy (the result matches the correct query's result) on 100 real questions; share of questions answered vs refused.
- **Week 1:** collect real questions from analysts with their correct SQL; write the 20 core metric definitions.
- **Trap:** a correct-looking query with the wrong business definition (gross vs net). It's wrong with full confidence. Define metrics once; check against known totals.

### 7 · Summaries and reports
- **Is:** meeting notes, document summaries, weekly reports, first drafts.
- **Layers:** L4 · L5 · L7 · P3 (judge validated against people).
- **Start:** a fixed structure (sections, length) as structured output → every factual sentence tied to its source passage → code checks for numbers and names appearing in the source → a person edits before it's sent.
- **Measure:** factual errors per summary (pass/fail judge validated against people, Part 5); missing key points vs a person's list; editing time saved.
- **Week 1:** have a person write "must include" points for 30 sources; score coverage and errors.
- **Trap:** scoring with "fluency" or ROUGE. Summaries fail by inventing or omitting facts; measure those.

### 8 · Search
- **Is:** a search box over products, documents, tickets, code.
- **Layers:** L4 · L1 (filters, snippets) · P2 (log queries and clicks).
- **Start:** BM25 → add embeddings (hybrid) → rerank the top 50 → filters (date, type, tenant). Use query logs to find failing queries.
- **Measure:** recall@10 and NDCG@10 on 100 real queries with judged results; online: click-through, zero-result rate, reformulation rate.
- **Week 1:** pull the top 200 real queries and the zero-result ones; judge results for 50.
- **Trap:** skipping the keyword baseline. Full-text search often ties embeddings and is far faster *(Jason Liu)*. Exact matches (codes, names, IDs) need keyword search.

### 9 · Recommendations
- **Is:** "for you", "related items", "people also bought".
- **Layers:** L4 (events, features) · batch training (Part 9) · online ranking · P3 (A/B).
- **Start:** most popular and co-occurrence ("bought together") → two stages: retrieve a few hundred candidates (item embeddings) → rank with gradient boosting on user, item and context features → business rules (no out-of-stock, diversity).
- **Measure:** offline recall@k / NDCG@k on the next real interaction (time split); online: clicks, conversion, revenue, **with an A/B test**.
- **Week 1:** build the popularity and co-occurrence baselines; measure them on last week's data.
- **Trap:** offline gains that vanish online, and feedback loops (you only learn about what you showed). Keep some exploration and a random holdout.

### 10 · Tabular prediction (churn, fraud, risk, pricing, lead scoring)
- **Is:** predict an outcome for each customer, order or transaction.
- **Layers:** L4 (point-in-time features) · training (Part 9) · batch or online scoring · monitoring.
- **Start:** a label definition, a time-based split, a heuristic baseline, then LightGBM/XGBoost/CatBoost; threshold chosen by cost; batch scoring if hours-old predictions are fine.
- **Measure:** the metric that matches the action (e.g. recall in the top 200 the team can call); calibration if people read the probability; lift over the heuristic; per-segment results.
- **Week 1:** define the label; build the dataset with point-in-time joins; beat the heuristic or find out why not.
- **Trap:** leakage. A near-perfect score means a feature knows the future (Part 9 checklist).

### 11 · Forecasting (demand, revenue, load)
- **Is:** predict future values of a series, often for many items or stores.
- **Layers:** L4 · training (Part 9) · batch scoring · monitoring.
- **Start:** plot the series → last value and seasonal naive baselines → lag and rolling features + calendar features + gradient boosting, validated walk-forward; ETS/ARIMA for a single series.
- **Measure:** MAE vs seasonal naive, per item and overall, on a test period of at least one full season; the business cost of over- vs under-forecasting.
- **Week 1:** baselines with walk-forward validation; error by item.
- **Trap:** random splits (future leaks into training), and a test period shorter than one seasonal cycle *(AIEFS time-series)*.

### 12 · Vision (inspection, document images, counting, detection)
- **Is:** classify, find, or outline things in images or video.
- **Layers:** L4 (image pipeline) · training (Part 9) · L8 (GPU or edge device) · monitoring.
- **Start:** first try a multimodal LLM or CLIP zero-shot on 50 images (no training) → if not good enough, fine-tune a pretrained model (`timm` for classification; YOLO-family for detection; U-Net for segmentation) → collect hard examples from production.
- **Measure:** per-class precision and recall (classification); mAP@0.5:0.95 (detection); IoU/Dice per class (segmentation); speed on the target device.
- **Week 1:** label 200 images with clear rules; check two people agree; train a linear probe baseline.
- **Trap:** test images from the same session or camera as training images (near-duplicates leak); lighting or camera changes in production. Split by session or site.

### 13 · Speech and voice
- **Is:** transcription, call analysis, or a voice assistant that talks back.
- **Layers:** L1 (audio streaming) · L5 · L8 · P1 (consent, personal data).
- **Start, transcription:** a pretrained speech model (Whisper-family or a speech API) → speaker labels if needed → LLM for summaries or extraction (Cards 2, 7). **Voice assistant:** streaming speech-to-text → a fast model → streaming text-to-speech; handle interruptions.
- **Measure:** word error rate on your own recordings (accents, noise, jargon); for voice agents, voice-to-voice latency (aim for about a second or less, a common rule of thumb) and task success.
- **Week 1:** record or collect 30 real samples; measure word error rate; list the domain words it gets wrong.
- **Trap:** testing on clean audio. Real calls have noise, crosstalk and accents. Recordings need consent and are personal data (Part 6).

---

## What every card has in common
1. **A golden set from real data in week one**, with a person's answers.
2. **A baseline** (no AI, or the simplest AI) measured before building.
3. **The thinnest end-to-end version** through every layer it needs (Part 8).
4. **Code checks** on every output that code can check.
5. **The improvement loop** (Part 5) until the frozen targets are met.
6. **Shadow → canary → A/B** before everyone gets it (Part 6).

Sources: Applied LLMs; Anthropic; Jason Liu; Eugene Yan; Hamel Husain; Google Rules of ML; AIEFS rag, ocr-documents, time-series, computer-vision, agent-failure-modes; Part 9 sources.

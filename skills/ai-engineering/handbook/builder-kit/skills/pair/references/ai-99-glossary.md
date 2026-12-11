<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Glossary · every term in the manual, A–Z

*Each term in plain words, and the part where it is used. The same terms are explained at the top of each part.*

| Term | Plain words | Why it matters | Part |
|---|---|---|---|
| **Abstention** | "I can't support an answer", instead of guessing | Safe, but too much of it is a failure too | 3 |
| **ADR** | Architecture decision record: a short note of one important decision and why | Future-you knows why | 2 |
| **Agent / workflow** | An agent picks its own next step; a workflow's steps are fixed in code | Workflow first; an agent only when steps can't be known | 3 |
| **Agreement / kappa** | How often two graders agree; kappa corrects for luck | A judge needs about 0.7+ kappa, or 90%+ agreement, on 50+ items | 5 |
| **API gateway** | The front door for requests: authentication, rate limits, quotas | Needed once you have several services or outside API customers | 8 |
| **Assertion** | A code check on an output (has a citation, valid JSON, figure matches) | Cheap, instant, runs on every change | 5 |
| **Backfill** | Re-running a pipeline over past data | How you fix history after a bug | 6 |
| **Baseline** | What people do today without your product, or the simplest possible version | You must beat it | 1, 5 |
| **Batch vs online serving** | Predict for everyone on a schedule / predict on request in milliseconds | Batch is cheaper and simpler | 9 |
| **Batching** | Serving many requests together | More users per GPU; doesn't speed up one request | 4 |
| **BM25** | Classic keyword search | Finds exact terms: codes, names, numbers | 3 |
| **Calibration** | Whether a predicted 70% really happens 70% of the time | Needed whenever people act on the probability | 9 |
| **Chunk** | A small piece of a document, a few hundred words | The unit that search finds | 3 |
| **CI / CD** | Continuous integration: tests run on every push. Continuous delivery: passing code can ship at any time | Problems are caught in minutes | 2 |
| **Circuit breaker** | Code that stops calling a failing service for a while and returns a fallback | Stops one failure turning into a retry storm | 8 |
| **Class imbalance** | One class is rare (fraud 0.1%) | Accuracy becomes meaningless | 9 |
| **Classification / regression / ranking** | Predict a category / a number / an order | Decides the metric | 9 |
| **Commit / branch / PR** | A saved change / a parallel line of work / a request to merge a change, with review | Small, reviewed changes break less | 2 |
| **Confidence interval (CI)** | The range the true score probably lies in | At n = 30, ±15–18 points: small differences are noise | 5 |
| **Constrained decoding / grammar** | The runtime only lets the model write tokens that fit the schema | 100% valid shape, even for small models | 3 |
| **Context window** | Everything the model sees in one call | Finite: more isn't better | 3 |
| **Cross-validation (k-fold)** | Split the training data k ways; train k times, each time testing on a different part | A steadier score on small data | 9 |
| **Data contract** | An agreed, versioned description of a dataset: fields, types, freshness | Producers can't silently break consumers | 6 |
| **Dead-letter queue (DLQ)** | Where failed background jobs go so they aren't lost | Failures you can see and replay | 8 |
| **Decode** | The model writing its answer, one token at a time | Long answers are slow to finish | 4 |
| **Deploy: rolling / blue-green / canary** | Replace servers gradually / switch between two full copies / send a small share of traffic to the new version first | How to ship without betting everything | 6 |
| **Dev set / test set** | Dev: used while building, look as much as you like. Test: **locked**, used once at the end | If you tune on the test set, the result is meaningless | 5 |
| **Drift** | The world changes: inputs (covariate drift), the share of each answer (prior drift), or the relationship itself (concept drift) | Models decay; you must watch and retrain | 9 |
| **Durable execution** | A job whose state is saved after every step, so a crash resumes instead of restarting | Needed for long jobs and human approvals that wait hours | 8 |
| **Embedding** | A list of numbers that stands for the meaning of a text | Finds text with the same meaning in different words | 3, 9 |
| **Environment variable** | A setting given to the program from outside the code | Config and secrets stay out of the repo | 2 |
| **Environment: dev / staging / prod** | Your machine / a copy of production for testing / the real thing | Test where it matches production | 6 |
| **Error analysis** | Reading traces, noting what went wrong, grouping and counting the failures | Tells you what to fix first | 5 |
| **Error budget** | 100% minus the SLO: how much failure you can afford | Budget left → ship. Budget spent → fix reliability | 6 |
| **Eval** | A repeatable test of output quality on fixed cases | The scoreboard | 5 |
| **Extraction** | Pulling specific fields out of documents into a table | Checkable by code, so it can be very reliable | 10 |
| **Failure taxonomy** | The grouped list of failure types, with counts | 3 types often cause 60%+ of failures | 5 |
| **Feature** | One input column the model learns from (age, last purchase date, word counts) | Good features beat clever models | 9 |
| **Feature flag / toggle** | An on/off switch for a feature, without redeploying | Ship code dark, release later | 2 |
| **Feature store** | One place that defines features once and serves them both for training and live | Removes skew at scale | 9 |
| **Few-shot** | Worked examples in the prompt | 3–5, varied, one showing a refusal | 3 |
| **Fixture** | A prepared test case, often one per known failure | Proves a bug stays fixed | 2 |
| **Frozen target** | A threshold written down **before** building, and not changed after | Stops you fooling yourself | 1 |
| **GGUF, AWQ, GPTQ** | File formats for shrunk models. GGUF runs on CPUs and small GPUs (llama.cpp, Ollama); AWQ and GPTQ run on server GPUs (vLLM) | Pick the format your runtime runs fast | 4 |
| **Golden set** | Real questions with checked answers | What you score against | 5 |
| **Golden signals** | Latency, traffic, errors, saturation | The four things to watch on any service | 6 |
| **Gradient boosting** | Many small decision trees, each correcting the last (XGBoost, LightGBM, CatBoost) | The default for tables | 9 |
| **Guardrail** | A check before or after the model: injection, PII, toxicity, topic | Stops bad input and bad output | 3 |
| **Human-in-the-loop (HITL)** | A person reviews or approves some outputs before they take effect | Lets you ship before the model is perfect | 10 |
| **Hybrid search / RRF** | Keyword + meaning search, merged by rank (Reciprocal Rank Fusion) | The default: each catches what the other misses | 3 |
| **Hyperparameter** | A setting you choose, not learned (tree depth, learning rate) | Tuned on validation, never on test | 9 |
| **Idempotent** | Running it twice has the same effect as once | Safe retries | 2 |
| **Identity (AuthN / AuthZ)** | AuthN: who are you? AuthZ: what may you do? | Every object checked on the server, every request | 8 |
| **Inference server** | Software that runs a model on your own GPUs and serves it as an API (vLLM, SGLang, TGI) | Only when you host your own models | 8 |
| **KV cache** | The model's working memory for the text so far. It grows with every token | Long contexts and many users eat memory | 4 |
| **Label / target** | The answer you want the model to predict, for past examples | No labels, no supervised ML | 9 |
| **Layer** | One job in the request path: receive, decide, fetch context, call a model, act, check | Each layer has one owner and one interface | 8 |
| **Leakage** | Training data contains information not available at prediction time (future data, the answer in disguise) | Perfect test scores, useless model | 9 |
| **Least privilege** | Every person, service and model gets only the access its job needs | Limits the damage of any mistake | 6 |
| **Lineage** | What each dataset was built from | Tells you what to rebuild after a bug | 6 |
| **Lint / format / type check** | Automatic checks for mistakes, style and type errors | Free bug-catching | 2 |
| **LLM judge** | A model that grades outputs code can't grade | Only after it agrees with human grades | 5 |
| **Lockfile** | A file that pins the exact version of every dependency | The same code installs the same way everywhere | 2 |
| **LoRA / QLoRA** | Cheap fine-tuning that trains a small add-on instead of the whole model. QLoRA does it on a shrunk model | Fine-tuning on a small GPU | 4 |
| **Lost in the middle** | Models miss facts placed in the middle of a long context | Best material first and last | 3 |
| **Memory bandwidth** | How fast memory can be read, in GB per second | **Sets the ceiling on how fast words come out** | 4 |
| **Model gateway** | One module every model call goes through: pinned model, timeout, retries, fallback, cost cap, logging | Swap models, cap spend and see everything in one place | 8 |
| **Model registry** | A record of every trained model: data version, code version, metrics, who approved it | Rollback and audit | 9 |
| **Monolith / microservice** | One deployable program / many small programs talking over a network | **Start with a monolith** | 2 |
| **MRR / nDCG** | How high the right passage ranks | When recall is fine but the right passage is too low | 3 |
| **OLTP / OLAP** | The app's live database / the analysis database | Keep heavy analysis off the live database | 6 |
| **Orchestrator** | The code that decides the steps: a fixed workflow or an agent loop | Where most bugs live | 8 |
| **Outcome** | The change in the world that shows the product works, as a number | "Support agents answer a refund question in under 1 minute, right 70%+ of the time" | 1 |
| **Overfitting / underfitting** | Memorises training data and fails on new data / too simple to learn the pattern | Train vs validation gap shows it | 9 |
| **Paired comparison** | Two versions scored on the same cases | Removes luck from "is B better than A?" | 5 |
| **Parameters (7B, 70B)** | The numbers inside a model. "7B" means 7 billion | More parameters: smarter, but bigger and slower | 4 |
| **Partition** | One slice of a table, often one day's data | Re-run one slice, not everything | 6 |
| **PII** | Personally identifiable information: names, phone numbers, IDs | Must be kept out of logs and third-party calls | 3 |
| **Pipeline** | A sequence of steps that moves and transforms data | Ingest → clean → index is a pipeline | 6 |
| **Plane** | A concern that runs through **every** layer: guardrails, observability, evaluation, cost and config | Drawn as one box, it gets built in one place and missed everywhere else | 8 |
| **Playbook / card** | A starting recipe for one kind of product | Saves you designing from zero | 10 |
| **Point-in-time join** | Joining features as they were **at the moment** of each prediction, not as they are today | Prevents the most common leakage | 9 |
| **Postmortem** | A blameless write-up after an incident: what happened, why, what changes | The same failure doesn't happen twice | 6 |
| **PR-AUC / ROC-AUC** | Summary scores over all thresholds | PR-AUC is honest when positives are rare | 9 |
| **Precision / recall** | Of the items flagged, how many were right / of the right items, how many were flagged | Choose by the cost of each mistake | 9 |
| **Precision: FP16, INT8, Q4** | How many bytes each parameter takes: 2, 1, or about half | Fewer bytes means a smaller, faster model, with a little lost quality | 4 |
| **Prefill** | The model reading your whole prompt before it writes | Long prompts are slow to start, especially on a CPU | 4 |
| **Primary metric / guardrail** | The one number you're trying to raise / the numbers that must not get worse | One goal, a few limits | 1 |
| **Prompt injection** | Text in a document or input that tries to give the model orders | The top LLM threat (OWASP LLM01) | 3 |
| **PSI** | Population Stability Index: how much a feature's distribution moved | < 0.1 stable, 0.1–0.25 watch, > 0.25 significant | 9 |
| **Quantization** | Shrinking a model to fewer bytes per parameter | How a 7B model fits on a laptop | 4 |
| **RAG** | Retrieval-augmented generation: find passages, then give them to the model with the question | How a model answers from *your* documents | 3 |
| **recall@k** | Share of questions whose right passage is in the top k | **The** retrieval metric; measure it before answer quality | 3 |
| **Replay** | Re-scoring saved model outputs after changing only the code around the model | Minutes instead of hours | 5 |
| **Repo / version control (git)** | The project's files with their full history | Every change can be seen and undone | 2 |
| **Request path** | The steps one user request passes through, start to finish | What you trace, time and test | 8 |
| **Reranker / cross-encoder** | A second, slower model that re-orders the top results | Puts the right passage in the top 5 | 3 |
| **Rollback** | Going back to the last good version in one step | Your safety net | 6 |
| **Runtime / serving engine** | The program that runs the model: llama.cpp, Ollama, vLLM, SGLang, TensorRT-LLM | Each fits a different tier | 4 |
| **Sandbox** | An isolated place where code or a browser runs, with no access to secrets or the network unless allowed | Model-written code and web pages are untrusted | 8 |
| **SBOM** | Software bill of materials: the list of everything your software contains | Enterprise buyers ask for it | 6 |
| **Schema evolution** | Changing a data shape safely over time | Adding a field is safe; renaming one breaks things | 6 |
| **Scope: in / out** | What this version does and explicitly doesn't | Stops creep | 1 |
| **SemVer** | Version numbers MAJOR.MINOR.PATCH: MAJOR breaks things, MINOR adds features, PATCH fixes bugs | Users know what an upgrade will do | 2 |
| **Size dial** | How much process the project's size needs: S, M, L, XL | Same loop, more rigour as stakes grow | 1 |
| **SLI / SLO / SLA** | A measured ratio (e.g. good requests ÷ all) / your target for it / a contract promise with penalties | Reliability as a number | 6 |
| **Slice** | Results for one subgroup: question type, document type, user group | Averages hide the weak group | 5 |
| **SSO / OIDC / SAML** | Log in once with your company account / the protocols that make it work | Enterprise buyers require it | 8 |
| **Structured output / schema** | The model must return a fixed shape (JSON fields) | Code can check it | 3 |
| **Supervised / unsupervised** | Learning from examples with answers / finding structure without answers (clusters, anomalies) | Decides what data you need | 9 |
| **Technical debt** | Shortcuts that make later changes slower | Pay it down while it's small | 2 |
| **Text-to-SQL** | Turning a question in plain words into a database query | Easy demo, hard to make trustworthy | 10 |
| **Thin slice / walking skeleton** | The smallest end-to-end version: input → output, every step crude but connected | Shows the hard problems early | 1 |
| **Threshold** | The score above which you act ("flag as fraud if > 0.8") | Chosen by business cost, not left at 0.5 | 9 |
| **Throughput / goodput** | Tokens per second across all users / the share of requests that meet every speed target | Throughput shows efficiency; goodput shows whether users are served | 4 |
| **Time-box** | A fixed amount of time for a stage | Forces decisions | 1 |
| **Toil** | Manual, repetitive work a machine could do | Automate it | 6 |
| **Tool / function calling** | The model asks your code to run a function | Actions and live data | 3 |
| **TPOT** | Time per output token, after the first | Speed of writing | 4 |
| **Trace** | The full record of one request: input, passages, prompt, output, checks, time | What you read during error analysis | 5 |
| **Train / validation / test split** | Data to learn from / data to tune choices on / data locked for the final score | The test part is used once (Part 5) | 9 |
| **Training–serving skew** | Features computed differently in training and in production | Silent accuracy loss | 9 |
| **Transfer learning / fine-tuning** | Start from a model trained on a big dataset; train a little more on yours | The default for images, text, audio | 9 |
| **Triage** | Sorting incoming items by type and urgency, and sending them to the right place | One of the most valuable, safest AI jobs | 10 |
| **TTFT** | Time to first token: how long until the first word appears | What a waiting person feels | 4 |
| **Unit / integration / end-to-end test** | Tests one function / several parts together with real storage / the whole system as a user would | Many unit tests, fewer integration, very few end-to-end | 2 |
| **Upgrade trigger** | The measured signal that says a layer has outgrown its simple version | Upgrade on evidence, not on fashion | 8 |
| **User / job to be done** | The specific person, and the task they're trying to get done | You build for a job, not for a technology | 1 |
| **Verifier / checker** | Code that checks the model's output against the sources | Our biggest quality lever | 3 |
| **Voice-to-voice latency** | The time from the user stopping speaking to hearing the reply | Over about a second feels broken in conversation | 10 |
| **VRAM / RAM** | Memory on the graphics card / the computer's main memory | The model and its working memory must fit | 4 |
| **Workflow vs agent** | Workflow: code decides the steps. Agent: the model decides the next step | Workflows are cheaper, faster and testable. Agents only when steps can't be known | 8 |

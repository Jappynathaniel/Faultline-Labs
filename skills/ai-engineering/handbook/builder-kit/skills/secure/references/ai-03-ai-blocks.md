<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 3 · The AI building blocks

*Every AI product is assembled from the same blocks. For each one: what it is, the default to start with, the "if this, then that" rules, how you know it works, and the traps.*

**How to read a block:** start with the **Default**. Measure it. Change it only when a rule under **If…then** matches what the measurement shows.

**Prince's note.** In Anthropic's Contextual Retrieval study, retrieval failures fell from 5.7% to 1.9% (−67%) with no model change. The steps were context added to each chunk, BM25 alongside embeddings, and a reranker. At NurtureBoss, reading the failures showed that 3 issues caused over 60% of them, and fixing date handling took it from 33% to 95% *(Hamel Husain, Field Guide)*. **Fix the plumbing before you blame the model.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **RAG** | Retrieval-augmented generation: find passages, then give them to the model with the question | How a model answers from *your* documents |
| **Chunk** | A small piece of a document, a few hundred words | The unit that search finds |
| **Embedding** | A list of numbers that stands for the meaning of a text | Finds text with the same meaning in different words |
| **BM25** | Classic keyword search | Finds exact terms: codes, names, numbers |
| **Hybrid search / RRF** | Keyword + meaning search, merged by rank (Reciprocal Rank Fusion) | The default: each catches what the other misses |
| **Reranker / cross-encoder** | A second, slower model that re-orders the top results | Puts the right passage in the top 5 |
| **recall@k** | Share of questions whose right passage is in the top k | **The** retrieval metric; measure it before answer quality |
| **MRR / nDCG** | How high the right passage ranks | When recall is fine but the right passage is too low |
| **Context window** | Everything the model sees in one call | Finite: more isn't better |
| **Lost in the middle** | Models miss facts placed in the middle of a long context | Best material first and last |
| **Few-shot** | Worked examples in the prompt | 3–5, varied, one showing a refusal |
| **Structured output / schema** | The model must return a fixed shape (JSON fields) | Code can check it |
| **Constrained decoding / grammar** | The runtime only lets the model write tokens that fit the schema | 100% valid shape, even for small models |
| **Tool / function calling** | The model asks your code to run a function | Actions and live data |
| **Agent / workflow** | An agent picks its own next step; a workflow's steps are fixed in code | Workflow first; an agent only when steps can't be known |
| **Verifier / checker** | Code that checks the model's output against the sources | Our biggest quality lever |
| **Abstention** | "I can't support an answer", instead of guessing | Safe, but too much of it is a failure too |
| **Guardrail** | A check before or after the model: injection, PII, toxicity, topic | Stops bad input and bad output |
| **Prompt injection** | Text in a document or input that tries to give the model orders | The top LLM threat (OWASP LLM01) |
| **PII** | Personally identifiable information: names, phone numbers, IDs | Must be kept out of logs and third-party calls |

---

## Block 1 · Ingest: documents in
**What it is:** turning PDFs, web pages, spreadsheets and scans into clean text, with page and position kept.

**Default:**
- Text PDFs: `pdftotext -layout`. Turn runs of 3 or more spaces into ` | ` so table columns survive. Keep one record per page.
- Store each document's SHA-256 and each chunk's page and offset, so every answer can point to its source.

**If…then:**
- **Charts or visual tables matter:** render each page as an image (180 DPI) and use a vision model, or page-image retrieval (ColPali, ColQwen). These score about 80% against 50–60% for text retrieval on visual documents. *(AIEFS ocr-documents)*
- **Scanned pages:** use OCR (Tesseract, PaddleOCR) or a vision LLM, and check the character error rate on 20 pages. Target under 2%.
- **Forms or invoices at scale:** use a layout model plus rules.
- **Documents change:** compare by hash and re-index only the changed parts.

**Measure:** a parse check. Take 20–50 known facts and the pages they're on, and confirm each fact appears in your extracted text. Aim for 95%+; anything missing is a parsing bug to fix before tuning retrieval.

**Traps:**
- Tables flattened into word soup.
- Page numbers off by one: decide whether pages count from 0 or 1, and write it down.
- Chart values lost by OCR.

## Block 2 · Chunk: cut into pieces
**What it is:** splitting text into pieces that search can find and the model can read.

**Default:**
- 256–512 tokens (about 200–400 words), 50-token overlap.
- Recursive split: paragraphs, then sentences.
- One page never mixes into another; the page number stays on every chunk.

**If…then:**
- **Structured docs** (Markdown, contracts, reports): cut at headings and sections.
- **Chunks lose meaning out of context**, as in "the company's revenue grew…": add 50–100 words of context to each chunk before indexing (*contextual retrieval*). Combined with hybrid search and reranking, this cut retrieval failures by 67%. *(Anthropic, Contextual Retrieval)*
- **Answers need more text than one chunk:** search small chunks, return the parent section.
- **Semantic chunking:** set a minimum size, or you get 40-token scraps.

**Measure:** recall@5 on 100–200 real questions, including some the corpus cannot answer. Compare 2–3 chunk sizes and keep the best. With only 30–50 questions, differences under about 5 points are noise.

**Traps:**
- One vector per long document: it averages all its topics and matches nothing.
- Choosing chunk size by taste instead of recall.

## Block 3 · Embed and index
**What it is:** turning chunks into vectors and storing them for fast search.

**Default:**
- `BAAI/bge-small-en-v1.5` (384 numbers, runs on CPU). Normalise the vectors. It is a cheap starting point, not a choice: before locking it, compare it with one stronger model on your own recall.
- Exact search under about 100K chunks. HNSW above that.
- Postgres + pgvector, or files (FAISS/NumPy) for small projects.

**If…then:**
- **Over about 10M vectors:** HNSW or IVF. Over 100M: compressed indexes (IVFPQ, binary vectors plus rescoring).
- **Storage is tight:** cut Matryoshka embeddings to 256 dimensions, losing about 3–5%. Never go below about 128.
- **A new embedding model:** switch only if it wins by more than 3 points of recall on **your** questions. Leaderboard rank isn't enough.

**Measure:** recall@1, @5 and @10 on your own questions, plus p99 search time.

**Traps:**
- A missing query prefix. Some models, like bge, expect one; leaving it out loses 3–5 points.
- Different models or settings for queries and documents.
- Re-embedding everything when one document changes.

*(AIEFS embeddings-vector-search)*

## Block 4 · Retrieve: find the right passages
**What it is:** given a question, return the few passages most likely to hold the answer.

**Default:**
1. **Scope first:** filter to the documents the user may see, and the one they named. Access control comes **before** scoring.
2. **Search:** BM25 + embeddings, about 40 candidates each, merged with RRF (k = 60).
3. **Rerank:** a cross-encoder (MiniLM, bge-reranker) re-orders the top 30–50.
4. **Hand over:** the top 5–10 passages to the model. **One passage per page,** no duplicates.

**If…then:**
- **Exact codes, names or numbers are missed:** add or strengthen BM25.
- **Recall is fine but the right passage ranks low:** add a reranker, with a candidate pool at least 3× the final k.
- **Questions target one kind of document or section** (a policy, a price list, last year's reports): store that as metadata on each chunk and **filter on it** before searching.
- **Compound questions** ("X and Y"): split the question and search each part.
- **Knowledge base under about 200K tokens (about 500 pages):** try putting it all in the prompt before building RAG. *(Anthropic)*
- **Search score below a threshold:** refuse. A bad passage is worse than none. Set the threshold on the dev set, between the scores of answerable and unanswerable questions, and recheck it after every re-index.

**Measure:** recall@5 first, then MRR. Slice by question type: averages hide the weak type.

**Traps:**
- Mixing raw BM25 and cosine scores. Fuse by rank.
- Reranking hundreds of passages on CPU, which is slow: cross-encoders are 100–1000× slower than embeddings.

## Block 5 · Prompt and context
**What it is:** the instructions, examples and passages the model sees.

**Default:**
- **Order:** role and task → rules → passages, each tagged with its source → examples → **question last.** Put the stable parts first so caching works.
- **System prompt:** clear sections, under about 500–1,000 tokens.
- **Examples:** 3–5, varied, synthetic (never test items), and one showing a refusal.
- **Temperature:** 0 for extraction, code and checking; about 0.3 for summaries.
- **Prompts are files,** versioned (`name@N`), with a changelog line saying which failure each change fixes.

**If…then:**
- **The model makes the same kind of mistake twice:** add one worked example of the right way. Use a fictional example (a made-up company), never a test item.
- **Simple lookups:** no "think step by step"; it adds 50–200 tokens and no accuracy.
- **High-stakes reasoning:** ask several times (N = 5, temperature 0.7) and accept only if 80% or more agree. Otherwise escalate.
- **A long conversation:** summarise old turns once history passes about 5,000 tokens.
- **Many tools:** send only the tools relevant to this request.

**Measure:** the eval set after **every** prompt change. Without it, a prompt edit is a guess.

**Traps:**
- Long lists of contradictory rules.
- Dumping 100K tokens: a curated 10K often wins.
- The key fact in the middle of a long context.
- Benchmark items inside your examples, which is cheating.

*(AIEFS prompt-engineering, context-engineering; Anthropic, context engineering)*

## Block 6 · Structured output
**What it is:** making the model answer in a fixed JSON shape that code can check.

**Default:**
- A Pydantic or JSON Schema.
- Constrained decoding where available: llama.cpp grammar, or the provider's strict mode.
- **Field order is thinking order:** evidence or quotes first, then calculations, then the answer, then the abstain flag. A model writes in order, so the answer is built on the evidence.

**If…then:**
- **Validation fails:** send the exact errors back and retry once. If that fails, abstain. If you often need more than 1–2 retries, the schema is the problem.
- **A field may be unknown:** make it required but allow null, so the model isn't forced to invent.
- **The output is truncated:** that's a defined abstention, never a crash. Raise the output cap if it happens often.

**Measure:**
- schema-valid rate: prompt-only JSON is 85–95%; constrained is 100%;
- **and** whether the values are right. Valid JSON isn't a correct answer.

**Traps:**
- The `answer` field before the `reasoning` field.
- JSON mode without a schema.
- A schema so strict that the model must invent values.

## Block 7 · Code around the model: compute and check
**What it is:** deterministic code that does what models are bad at, such as arithmetic, lookups and rules, and that checks every model output. This is the block most teams skip, and the one that makes an AI answer trustworthy enough to act on.

**Default:**
- **The model never does arithmetic.** It writes a formula such as `days_between("2026-03-01", "2026-03-19")` or `sum(120, 75, 40)`. Code evaluates it with a safe parser that allows only numbers and approved functions. *(Anthropic: give the model tools for what it's bad at)*
- **The checker verifies, in code:**
  - every quote exists in its cited passage;
  - every number in a formula appears in a quote;
  - every figure in the answer is quoted or computed.
- On failure: **one retry with the exact reasons,** then abstain.

**If…then:**
- **Abstention is high: read the refusal reasons first.** A checker that is too literal is a common cause of false refusals. The fixes:
  - **Normalise before matching quotes:** ignore differences in spaces, line breaks, quote marks and letter case.
  - **Equivalent forms:** 13.3% and 0.133 are the same value; so are 1,234 thousand and 1.234 million.
  - **Disagreement with code:** when the model's figure differs from the code's result, show the code's value, or abstain; never show the model's figure as checked.
  - **Contradiction check:** "rose from 20.0 to 19.9" is blocked.
- **A loosened rule:** add a test proving that invented quotes and invented figures are **still** blocked.
- **Measure a checker change without the model:** re-score the saved model outputs with the new checker. That takes minutes instead of a full run; then confirm with one live run.

**Measure:**
- **traceability:** the share of shown figures that are verifiable, which must be 100%;
- **abstention rate:** report it, and read every refusal reason;
- **confident-wrong rate:** wrong answers given with no warning.

**Traps:**
- A checker so strict that it blocks right answers.
- A loosening that lets wrong answers through. If a change adds right answers **and** wrong ones, keep it only if confident-wrong stays within its limit.
- Watch both numbers on every change.

## Block 8 · Choosing the model
**Default:**
- **Develop on the best model you can afford,** usually an API, to learn whether the task is possible at all. Then try smaller or local models and keep the smallest that passes the eval.
- Pin the exact version and file hash, never "latest".

**If…then:**
- **Data must stay local:** pick the best open model that fits your tier (Part 4).
- **Considering a bigger model:** run it on dev **before** switching, and decide by a rule written beforehand. Bigger isn't automatically better. Haiku with 10 good examples beat zero-shot Opus *(Applied LLMs)*, and Voiceflow lost 10% accuracy just by migrating its prompts to a newer model *(Applied LLMs)*.
- **Considering fine-tuning:** last resort. Use it only with 500+ examples, when prompt and RAG are already tuned (Part 4).

**Measure:** the same dev set, paired (the same questions for both models), with confidence intervals.

**Traps:**
- Picking by leaderboard.
- Switching without an eval.
- Mistaking "more abstentions" for "more careful".

## Block 9 · Tools and agents
**Default:**
- **Workflow first:** steps fixed in code, the model fills in a few. An agent only when the steps can't be known in advance.
- **Tools:**
  - names in `verb_noun` form, with "use when… / don't use for…" in the description;
  - typed, few parameters;
  - arguments validated by code before running;
  - per-tool timeout of about 30 s;
  - a loop limit of about 5 turns.
- Read tools and write tools are separate. Write tools are idempotent, and irreversible ones need human approval.

**If…then:**
- **The model picks the wrong tool:** the descriptions overlap. Merge or sharpen them. If a person can't choose between them, neither can the model. *(Anthropic)*
- **A tool keeps getting wrong arguments:** make mistakes impossible, for example absolute paths only, or enums instead of free text. *(Anthropic)*
- **A tool has more than 3 modes:** split it.
- **A tool errors:** return a structured error to the model; don't crash.

**Measure:**
- After a reported success, **check the real state.** Did the file or record actually change?
- Tag failures: invented tool, missing argument, scope creep.

**Traps:**
- An agent where a workflow would do: more cost, more latency, and errors that compound.
- Frameworks that hide the prompt.
- Retry storms. Cap retries at about 4 and add a circuit breaker.

## Block 10 · Guardrails and safety
**Default stack, cheapest first:**
1. length cap;
2. rate limit (10–50 requests per minute per user);
3. topic filter;
4. **PII redaction before the model call;**
5. injection check;
6. **the model;**
7. output checks (PII, toxicity, relevance, the verifier from Block 7).

- **Treat every retrieved passage, web page and tool result as untrusted data,** never as instructions. Quarantine pages carrying instructions at ingest.
- **Outputs are untrusted too:** escape them, and never pass them to `eval`, SQL or a shell.

**If…then:**
- **Personal or health data:** redact before any third-party call, and store only redacted text. Health data needs the right legal agreement with the provider.
- **Moderation:** a hosted moderation API, or Llama Guard self-hosted.
- **Unicode or emoji tricks:** normalise the text (NFKC) before checking.

**Measure:**
- run 50 adversarial prompts on every release;
- block rate on normal traffic under 5%.

**Traps:**
- Checking only input or only output.
- Secrets in the system prompt.
- No per-tenant filter in vector search.

*(AIEFS guardrails-moderation, security-compliance; OWASP LLM Top 10)*

## Block 11 · The gateway: every model call in one place
**Default:** one module is the only code that calls models. It owns:
- pinned model ids;
- timeouts and retries (exponential backoff + jitter, max about 3, only on rate limits, server errors and timeouts);
- the fallback chain;
- cost caps;
- caching;
- the trace of every call.

**If…then:**
- **Rate limit or server error:** retry, then fall back to the next model.
- **Other client errors:** stop.
- **Timeout:** retry once with a shorter prompt or a smaller model.
- **Everything is down:** serve the baseline (rules or a template) or a clear error. **Never a silent wrong answer.**
- **Many users:** add a semantic cache. A similarity threshold of 0.92–0.95 is safe; 0.85 serves wrong answers.

**Measure:** p50/p95 latency, error rate, fallback rate, cache hit rate, cost per request.

## Block 12 · Observability: see every call
**Default:** every call writes a trace with:
- request id;
- versions (model, prompt, index);
- inputs and outputs, redacted;
- tokens, cost and time;
- retries, abstentions and checker reasons.

**If…then:**
- **Production traffic:** review a sample weekly (about 20 traces).
- **Watch drift:** retrieval quality down 5% week on week is an alert.

**Traps:**
- No way to answer "why did it say that?" for a past request.
- Logs full of personal data.

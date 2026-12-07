<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# The Builder's Manual

*One handbook to build any software, AI or machine-learning product from scratch, from a weekend tool to an enterprise system: what to decide, in what order, the whole architecture at every size, the default for every block, how to measure it, and what to do when the number is bad.*

**Who it's for:**
- **A builder** who wants to make a product end to end and get it right first time.
- **A learner** who has studied the theory (courses, papers, tutorials) and now wants to **build** without drowning in scattered resources.

Hand it to anyone. It assumes basic Python and curiosity, nothing more. For the general software engineering side in depth (architecture, building blocks, testing, delivery, security, planning, 15 project types), use the companion [Software Engineering Handbook](se-README.md).

**How it's written:**
- Every technical term is explained in plain words where it first appears, in a "Terms used in this part" table at the top of each part. All of them are collected in the [Glossary](ai-99-glossary.md).
- Every rule says **where it comes from**: a named, public source.
- **"Prince's notes"** are margin notes from real, public builds: the tricks that worked and the traps that cost time, like annotations in a well-used textbook.

## The parts
| Part | What it answers | Read when |
|---|---|---|
| [1 · Start here](ai-01-start-here.md) | The 20 factors that decide whether a product works, the first five steps, and the size dial (S → XL) | Before every project |
| [2 · Software engineering](ai-02-software.md) | Repo layout, testing, CI, config and secrets, architecture, logging | Setting up any codebase |
| [3 · AI building blocks](ai-03-ai-blocks.md) | 12 blocks (ingest, chunk, embed, retrieve, prompt, structured output, code checks, model choice, tools and agents, guardrails, gateway, observability), each with default, if-then rules, measure, traps | Building the AI part |
| [4 · Compute](ai-04-compute.md) | Memory and speed arithmetic, what runs on CPU / small GPU / big GPU / API, latency and cost levers, fine-tuning | **Day one**, before the design |
| [5 · Evaluation and iteration](ai-05-evals-and-iteration.md) | Golden sets, scoring, judges, honest statistics, the improvement loop, and the symptom → fix table | Every working day |
| [6 · Data, operations, security](ai-06-data-ops-security.md) | Pipelines, storage, deploy and rollback, SLOs, monitoring, the OWASP and LLM risk lists | Before users arrive |
| [7 · Prince's notes](ai-07-princes-notes.md) | Lessons from real public builds, techniques worth stealing, traps, where experts disagree and our default, the 15 costliest mistakes, the reading list | Any time. Add to it after each project |
| [8 · Reference architecture](ai-08-reference-architecture.md) | The whole system on one map: 8 layers and 4 planes, what to use at each size (S → XL), when to upgrade each piece, and how to judge any architecture diagram | Designing the system, and before adding any big tool |
| [9 · Machine learning and deep learning](ai-09-machine-learning.md) | When to train your own model; splits and leakage; models by data type (tables, text, images, time series, audio, recommendations); metrics; training recipe; serving; drift | Any project that predicts, ranks, forecasts or sees |
| [10 · Playbooks](ai-10-playbooks.md) | 13 recipes: document Q&A, extraction, triage, support assistant, task agent, text-to-SQL, summaries, search, recommendations, tabular prediction, forecasting, vision, speech | **First**, to find where your project starts |
| [Glossary](ai-99-glossary.md) | Every term, A–Z | Whenever a word is unclear |

## Find what you need
| Your question | Go to |
|---|---|
| "I have an idea. Where do I start?" | Part 10 (find your card) → Part 1 (frame it) |
| "What does the whole system look like, and what do I need at my size?" | Part 8 |
| "Should I use an LLM, train a model, or write rules?" | Part 9, Step 0; Part 1 factor map |
| "Will it run on my hardware? What will it cost?" | Part 4 |
| "How do I build retrieval / prompts / agents / checks?" | Part 3 |
| "How do I train, evaluate and deploy my own model?" | Part 9 |
| "My numbers are bad. What do I fix?" | Part 5, symptom → fix table |
| "How do I set up the repo, tests and CI?" | Part 2 |
| "How do I ship and keep it running safely?" | Part 6 |
| "What do the experts disagree on, and what's the default?" | Part 7 |
| "What does this word mean?" | Glossary |

## The whole method on one page
1. **Find your playbook, then frame** the user, their job, the outcome number, the baseline, the risk and the scope. Half a page. *(Parts 10, 1)*
2. **Check compute and data on day one.** Time one real call; look at 10 real inputs. *(Parts 4, 6)*
3. **Build a golden set and measure two baselines:** the no-AI way and a naive AI version. Lock a test set if you'll make a claim. *(Part 5)*
4. **Walking skeleton:** the thinnest end-to-end version through every layer, at size S, saving everything per case. *(Parts 1, 3, 8)*
5. **The loop:**
   1. run;
   2. **read the failures**;
   3. group and count them;
   4. fix the biggest in the cheapest place (data → retrieval → code checks → prompt → model → fine-tune);
   5. add a test;
   6. re-measure, paired.

   *(Part 5)*
6. **When dev meets every target, run the locked test once.** That number is your claim. *(Part 5)*
7. **Ship safely:** shadow → canary → A/B, rollback, monitoring, spend caps, and a weekly look at real traces. *(Part 6)*
8. **Grow the architecture only on evidence:** upgrade a layer when its trigger fires, never before. *(Part 8)*

**Rules that hold at every size:**
- code does the arithmetic;
- every model call goes through one gateway;
- targets are frozen before the build;
- a failed check is a to-do list, not a verdict;
- secrets never go in the repo;
- record every run.

## Real examples used throughout
Every "Prince's note" is a real, public case with its source named. The best-known:

| Case | What happened | Source |
|---|---|---|
| NurtureBoss | Reading traces showed 3 issues caused over 60% of failures; fixing one took date handling from 33% to 95% | Hamel Husain |
| Honeycomb | An LLM judge reached over 90% agreement with an expert in 3 rounds | Hamel Husain |
| Anthropic, Contextual Retrieval | Retrieval failures fell 67% without changing the model | Anthropic |
| Voiceflow | Moving to a newer model version lost 10% accuracy | Applied LLMs |
| BloombergGPT | A custom finance model was matched by general models within a year | Applied LLMs |

The rest are in [Part 7](ai-07-princes-notes.md).

## How to use it with an AI coding assistant
This manual decides **what** to build and **how good** it must be; an assistant such as Claude Code can do most of the typing. For each task, give it:
1. your half-page frame;
2. the block's default from Part 3;
3. the eval command;
4. the instruction "change one thing, run the eval, show me the paired result before and after".

You review the diff and the numbers.

## Learning path (if you're new): six weeks
| Week | Do | Read |
|---|---|---|
| 1 | Set up a repo the Part 2 way. Build a keyword search over 20 documents. Measure recall@5 on 30 questions | Parts 1, 2, 5 (golden set) |
| 2 | Add embeddings, hybrid search and a reranker. Measure each step. Add a model answer with quotes and a structured output | Part 3, Blocks 1–6 |
| 3 | Add the code checker and calculations. Run the loop: read 30 failures, fix the top type, re-measure | Part 3, Block 7; Part 5 |
| 4 | Time it on your hardware; make it fast enough. Add a gateway, traces and a spend cap. Deploy with rollback | Parts 4, 6 |
| 5 | Draw your system on the Part 8 map at your size. Then build one ML project: a tabular prediction or forecast (Part 10, Card 10 or 11) with a time split, a baseline and gradient boosting | Parts 8, 9 |
| 6 | Pick a playbook card for a real problem you have. Run the first-week plan, then the loop | Part 10 |

At the end you'll have a cited, measured, deployable AI product, a trained and monitored ML model, and the habits to build the next one at any size.

## Licence and sources
Summaries of external sources are credited inline and listed in [Part 7](ai-07-princes-notes.md#reading-list-the-sources-behind-this-manual). Figures marked *AIEFS* come from *AI Engineering from Scratch* (MIT licence).

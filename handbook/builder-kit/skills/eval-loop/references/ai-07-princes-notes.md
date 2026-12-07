<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 7 · The Prince's notes: what the textbooks leave out

*Margin notes: tricks that worked, traps that cost time, and what to do where the experts disagree. Add to this page after every project. It's the most valuable page in the manual.*

## Lessons from real, public builds
Each lesson comes from a named, documented case.

| # | What happened | The lesson | Source |
|---|---|---|---|
| 1 | **NurtureBoss** (real-estate assistant): reading traces showed 3 issues caused over 60% of failures; fixing date handling took it from 33% to 95% | Error analysis first. Fix the biggest failure type | Hamel Husain, *A Field Guide to Rapidly Improving AI Products* |
| 2 | **Honeycomb** (query assistant): the LLM judge reached >90% agreement with one expert after 3 rounds of comparing grades | Validate judges against a person, and iterate the judge prompt | Hamel Husain, *Field Guide* |
| 3 | **Rechat** (real-estate CRM AI): hundreds of small code assertions ran on every change; L1 assertions, L2 human and model review, L3 A/B tests | Cheap tests on every change make AI iteration fast | Hamel Husain, *Your AI Product Needs Evals* |
| 4 | **Anthropic, Contextual Retrieval:** context per chunk + BM25 + reranking cut retrieval failures from 5.7% to 1.9% | Retrieval plumbing beats model swaps | Anthropic |
| 5 | **Anthropic, SWE-bench agent:** the team spent more time on tools than on the prompt; requiring absolute file paths removed a whole class of errors | Design tools so mistakes are impossible | Anthropic, *Building effective agents* |
| 6 | **Voiceflow:** migrating prompts to a newer model version lost 10% on intent classification | Pin models; re-run evals before any switch | Applied LLMs |
| 7 | **Haiku vs Opus:** a small model with 10 good examples beat the large model with none | Try small + examples before big | Applied LLMs |
| 8 | **BuzzFeed:** fine-tuned open models cut costs about 80% | Fine-tune for cost at high volume, once the task is stable | Applied LLMs |
| 9 | **BloombergGPT:** a costly custom finance model was matched by general models within a year | Don't pretrain or over-invest in custom models early | Applied LLMs |
| 10 | **An LLM support bot** was pulled after 2 weeks when an A/B test showed 12× the losses | A/B test before full launch; measure business outcomes | Eugene Yan, *Patterns for Building LLM-based Systems* |
| 11 | **Prompt caching:** moving dates and request ids out of the cached prefix raised the cache hit rate from 7% to 74% | Stable text first, dynamic text last | AIEFS llm-cost-caching |
| 12 | **Load test:** a test with identical prompts "held 500 users"; production failed at 200 because real prompts don't hit the cache | Load test with varied, realistic prompts | AIEFS inference-load-testing |
| 13 | **A RAG product:** after one new client, "deadline" questions jumped from 2% to 80% of traffic, visible only per topic | Slice by topic; weight by volume × dissatisfaction | Jason Liu, *Systematically Improving Your RAG* |
| 14 | **Retrieval baselines:** full-text search tied embeddings on essays and was 10× faster | Always measure the keyword baseline | Jason Liu |
| 15 | **Google:** "If ML gives a 100% boost, a heuristic gets you 50% of the way" | You can launch without ML | Google, *Rules of Machine Learning* #1 |

## Techniques worth stealing
1. **Code does the arithmetic.** The model writes a formula, e.g. `sum(120, 75, 40)`; a safe parser computes it. If the model's sentence states a different number, show the code's value or abstain. *(Anthropic: give the model tools for what it's bad at)*
2. **Quote first, then answer.** Require verbatim quotes with their source, and check them in code after normalising spaces and punctuation. *(Anthropic, long-context prompting tips)*
3. **Field order is thinking order:** evidence → calculations → answer → abstain flag. Never the answer first. *(AIEFS structured-outputs)*
4. **Metadata filters.** Store the document type, section and date on every chunk and filter on them before searching. Cheap and strong. *(Anthropic, Contextual Retrieval; Jason Liu)*
5. **Replay saved outputs** after a code-only change: re-score without calling the model.
6. **Mix code-gradable items blind into a judge's sheet** for a free calibration check.
7. **Decide the decision rule before the experiment.** E.g. "B replaces A only if it beats A on the primary metric and no guardrail gets worse." *(Google Rules of ML; Eugene Yan)*
8. **Build a trace viewer early:** one screen per case, one-key labels. About 10× faster iteration. *(Hamel)*

## Traps that cost time
| Trap | Avoid it |
|---|---|
| Building the wrong thing (wrong user, wrong job, internal tool vs product) | Part 1, Step 1: who uses it, who pays, what number shows it works |
| Discovering slow compute late | One-call timing test on day one (Part 4) |
| Long jobs that die halfway | Make every long job resumable from saved per-case results |
| A "fix" that adds right **and** wrong answers | Watch confident-wrong on every change |
| Treating a failed gate as "stop" | A failed gate is a to-do list (Part 5) |
| A bigger model as the first fix | Error analysis first; the model is rarely the bottleneck |
| Number formats (`1,500`, `12%` vs `0.12`) | Normalise in code; teach the format in the prompt |

## Where the experts disagree, and our default
| Question | One side | Other side | **Our default** |
|---|---|---|---|
| Long context or RAG? | Under about 200K tokens, put it all in the prompt *(Anthropic)* | Long context won't replace RAG: cost and distraction *(Applied LLMs)* | Small, stable corpus and an API: try long context first. Large, changing corpus, local model or a citation need: RAG |
| Chunk size | A few hundred tokens *(Anthropic)* | 1,000 characters *(Fowler)* | 256–512 tokens, chosen by recall on your data |
| Agents | Pro-agent, multi-agent patterns *(OpenAI)* | Prefer deterministic workflows; errors compound per step *(Applied LLMs, Anthropic)* | Workflow first. One agent only when steps can't be known. Multi-agent only with evidence |
| Judge format | Pairwise comparison *(Applied LLMs, Eugene Yan)* | Pass/fail + critique *(Hamel)* | Pass/fail + reason for absolute quality; pairwise for A-vs-B |
| Judge strength | A weaker judge works with step-by-step reasoning *(Applied LLMs)* | The strongest judge you can afford *(Hamel)* | Strongest affordable, different family, validated either way |
| Fine-tuning | Most who did it regret it *(Applied LLMs)* | It fixed what prompting couldn't *(Hamel, Rechat)* | Last resort: 500+ examples, prompt and RAG maxed, a held-out comparison |
| Semantic cache | Useful *(Eugene Yan)* | Dubious, serves wrong answers *(Chip Huyen)* | Exact-match and prefix caching first. Semantic only at ≥ 0.92 similarity with monitoring |
| Frameworks | Use the vendor SDK *(OpenAI)* | Call APIs directly first *(Anthropic, Chip Huyen)* | Direct calls through your own gateway; adopt a framework only once you understand its internals |

## The 15 costliest mistakes, from every source
1. Skipping error analysis; buying tools and dashboards first. *(Hamel; Applied LLMs)*
2. Generic metrics ("helpfulness", BLEU, leaderboards) instead of your users' failures. *(Hamel; Eugene Yan)*
3. Trusting an LLM judge without checking it against people. *(Hamel)*
4. Tuning the answer before checking whether retrieval finds the right passage. *(Jason Liu)*
5. Agents and multi-agent systems where a workflow would do. *(Anthropic; Applied LLMs)*
6. Fine-tuning before the product works. *(Applied LLMs)*
7. Unpinned models and unchecked prompt migrations: Voiceflow lost 10% on a model switch. *(Applied LLMs)*
8. Write actions or public exposure without guardrails or approval. *(OpenAI; Chip Huyen)*
9. Not logging everything from day one, and vague feedback buttons. *(Chip Huyen; Jason Liu)*
10. Feature-date roadmaps for uncertain AI work. Plan experiments instead. *(Hamel)*
11. Secrets in git. *(12factor; OWASP)*
12. Throwing away raw data. *(Beauchemin)*
13. Microservices too early. *(Fowler)*
14. No rollback, and backups never test-restored. *(SRE book)*
15. No spend cap on model calls. *(OWASP LLM10)*

## Reading list: the sources behind this manual
**Open curriculum:** *AI Engineering from Scratch*, github.com/rohitg00/ai-engineering-from-scratch (MIT). Cheatsheets used:
- rag, rag-production, embeddings-vector-search, ocr-documents;
- prompt-engineering, context-engineering, structured-outputs, tool-calling;
- llm-evaluation, guardrails-moderation, security-compliance, production-llm-app, ml-system-design;
- quantization, edge-inference, inference-optimization, serving-engines-compared, vllm-serving, speculative-decoding;
- llm-cost-caching, llm-routing-gateways, lora-fine-tuning, inference-load-testing;
- ml-system-design, ml-model-comparison, time-series, computer-vision, nn-debugging;
- orchestration-patterns, production-agent-runtimes, agent-frameworks-compared, agent-failure-modes;
- phase 17 lessons 02, 08, 09, 12, 28.

**Practitioner writing (read for this manual):**

| Author | Pieces |
|---|---|
| Anthropic | "Building effective agents"; "Contextual Retrieval"; "Effective context engineering for AI agents" |
| Applied LLMs | "What We've Learned From A Year of Building with LLMs" (applied-llms.org) |
| Eugene Yan | "Patterns for Building LLM-based Systems & Products" |
| Hamel Husain | "Your AI Product Needs Evals"; "A Field Guide to Rapidly Improving AI Products" |
| Chip Huyen | "Building A Generative AI Platform" |
| Martin Fowler (site) | "Emerging Patterns in Building GenAI Products" |
| Google | "Rules of Machine Learning" (Zinkevich) |
| OpenAI | "A practical guide to building agents" |
| Jason Liu | "Systematically Improving Your RAG" |
| Anthropic | "How we built our multi-agent research system" |
| Cemri et al. | "Why Do Multi-Agent LLM Systems Fail?" (2025) |

**Canonical engineering texts** (summarised from their well-known content; most weren't fetched directly in this session):
- The Twelve-Factor App;
- Google SRE book;
- Software Engineering at Google;
- DORA metrics;
- Martin Fowler on testing, CI and feature toggles;
- OWASP Top 10 (2025) and OWASP Top 10 for LLM Applications (2025);
- C4 model; ADRs; Semantic Versioning;
- Beauchemin, "Functional Data Engineering";
- Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015);
- Grinsztajn et al., "Why do tree-based models still outperform deep learning on tabular data?" (NeurIPS 2022);
- Karpathy, "A Recipe for Training Neural Networks" (2019);
- Covington et al., "Deep Neural Networks for YouTube Recommendations" (2016);
- Chip Huyen, *Designing Machine Learning Systems* (2022);
- AWS Well-Architected.


# AI Engineering from Scratch — Learning Map

Dec 6, 2026 · Jasper Nathaniel

## How to use this map

> Note (Dec 11, 2026): this map was written for a two-track firm, so the tables still carry a **Gremlin** (product) column and a **Client work** column, and some rows point to the client SOPs now parked in `unsorted/firm-operations-sop.md`. For solo study, train to the higher of the two priorities, as the map already says.

*AI Engineering from Scratch* is an open course of 542 lessons in 20 phases (phase 00 to phase 19). This map is my training plan built on it. For every lesson it tells you why you are learning it: what it turns into at the firm, which standard in [The AI Engineering Manual](engineering-manual.md) it must meet, and which SOPs, stages and gates in [AI Engineering — Standard Operating Procedures](sop.md) you follow to build it. No lesson stays a tutorial: each one ends as something the firm keeps, whether tested code, a reusable component, a product feature, or a written decision not to build it.

**How to read the tables.** Each phase has one table, and each row groups lessons that end up in the same place. Read a row left to right: the *lessons*; what they *become* in the company; the *engineering standard* the result must meet (a section of The AI Engineering Manual); the *operating route*, meaning which SOPs you run to build it; and two *priority* columns, one for each kind of work the firm does. Unfamiliar words are explained in two glossaries: "Words used in this manual" in the SOP manual and "Terms used in this manual" in the Engineering Manual.

### The four routes

A route is what a lesson turns into once it's learned. There are four. **Learn:** understand it, keep a short note, build nothing permanent. **Component:** build a reusable part that the firm's products share. **Product:** ship it to customers as part of Gremlin. **Option:** write the idea down in the intake register and build nothing until a customer asks for it.

| Route | Work order type | SOPs it runs | Gate that closes it | What it leaves behind |
| --- | --- | --- | --- | --- |
| **Learn** | Research | OPS-04 (light), OPS-07, OPS-08 | Lesson exercise passes, plus a 200-word note | Lab code in `genesis/`; a note in `genesis/notes/` |
| **Component** | Component | OPS-04 to OPS-07, ENG-9.1 to ENG-9.3 | G4: tests and eval slice pass; card complete | A reusable library in `company/` with a component card |
| **Product** | Product or Feature | OPS-02 to OPS-08, the full path through S0–S7 | G5 ship decision, then G6 rollout | A shipped Gremlin capability with evals and traces |
| **Option** | None until promoted | OPS-02 only | G0, and only with a customer signal | A row in the intake register, nothing more |

**Priority labels.** The firm does two kinds of work, so every row has two priorities. The **Gremlin** column is for product work: building and running the firm's own hiring product (SOPs OPS-02 to OPS-08). The **Client work** column is for services: projects the firm delivers for a paying client (SOPs OPS-11 to OPS-13). Both columns use the same four labels. **Core:** learn it and build it within the next six months. **When needed:** learn it now and build it when a work order asks for it. **Learn only:** understand it, but don't build it into the company. **Skip for now:** this kind of work has no use for it yet, so park it. If the two columns disagree, train to the higher of the two; whether anything actually gets built is decided by a work order.

**Abbreviations in the tables.** *EM* is The AI Engineering Manual, followed by the section number: §3 component standards, §4 evaluation, §5 reliability, cost and latency, §6 safety and security, §7 code, testing and release. *OPS-nn* and *ENG-n.n* are SOP numbers in AI Engineering — Standard Operating Procedures: OPS for operating work, ENG for engineering work. *S0–S7* are the eight stages every piece of work passes through, and *G0–G6* are the pass/fail checkpoints (gates) between them. Both are defined in Part 0 of that manual.

## The topic map

Every lesson in all 20 phases appears below, grouped where lessons share a destination. Each group names what the lessons become in the company, the Engineering Manual standard that output must meet, the SOP route it travels, and its priority for each flow: Gremlin and client work.

### Phase 00 · Setup and tooling · 13 lessons

The whole phase is the company's day-one machinery. Do it first and once.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Dev environment, Python environments, Python for AI engineering, editor setup, terminal and shell, Linux for AI, Jupyter notebooks | The `company` repo skeleton and the default stack | EM §7 default stack and layout | SOP Part 0, Day one; decision DEC-001 | Core | Core |
| Git and collaboration, Docker for AI, debugging and profiling | The CI pipeline, containers and a profiling habit | EM §7 CI pipeline and release | SOP Part 0 CI checks | Core | Core |
| GPU setup and cloud, APIs and keys, data management | Spend caps, a secrets vault, the data register | EM §5 budgets; §6 secrets | Data register (SOP Part 0); a spend-cap decision record | Core | Core |

### Phase 01 · Math foundations · 22 lessons

Mostly Learn route. One group becomes a component: the statistics every eval verdict depends on.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Linear algebra intuition, vectors and matrix operations, matrix transformations, tensor operations, linear systems, singular value decomposition, dimensionality reduction, norms and distances | Understanding of embeddings and similarity search | EM §3 retrieval | Learn: Research work order | Core (learn) | Core (learn) |
| Calculus for ML, chain rule and autodiff, optimization, convex optimization, numerical stability | The ability to debug training and fine-tuning | EM §3 (adaptation decisions) | Learn: Research work order | Core (learn) | Core (learn) |
| Probability and distributions, Bayes' theorem, statistics for ML, sampling methods, information theory, stochastic processes | A `stats` library: bootstrap confidence intervals, Cohen's kappa, calibration curves | EM §4 rules 4 and 5 | Component work order; used at G3 and G5 | Core | Core |
| Graph theory | Foundation for the roles-to-skills knowledge graph | EM §3 retrieval; the knowledge manual | Learn, then a Component when the graph is built | When needed | When needed |
| Complex numbers, Fourier transform | Signal-processing background for audio | None | Learn only | Skip for now | Learn only |

### Phase 02 · ML fundamentals · 21 lessons

Classical ML is where the company's baselines and eval discipline come from.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| What is machine learning, linear regression, logistic regression, decision trees, support vector machines, kNN and distances, naive Bayes, ensemble methods, unsupervised learning | Cheap baseline models every AI design must beat | EM §4; the anti-pattern "no baseline" | OPS-04 step 4 (work-order heading 4) | Core | Core |
| Model evaluation, bias–variance, hyperparameter tuning, imbalanced data, feature engineering, feature selection | The core of the eval harness: splits, metrics, cross-validation | EM §4 | ENG-9.2 and ENG-9.3, gate G3 | Core | Core |
| Model monitoring and drift, feature stores and training–serving skew | Drift monitors on production inputs and scores | EM §5 observability | ENG-10.4, gate G6, kill alerts | Core | Core |
| ML pipelines, ML system design, anomaly detection, time series | Anomaly detection for cheating and unusual inputs; pipeline design | EM §5, §6 | Component work order when needed | When needed | When needed |

### Phase 03 · Deep learning core · 13 lessons

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| The perceptron, multi-layer networks, backpropagation, activation functions, loss functions, optimizers, regularization, weight initialization, learning-rate schedules, mini-framework | A from-scratch lab in `genesis/` | None (lab code) | Learn: Research work order, exit test | Core (learn) | Core (learn) |
| Intro to PyTorch, debugging neural networks | PyTorch as the default for any training work | EM §7 default stack | Learn; applied in Phase 10 adaptation | Core (learn) | Core (learn) |
| Intro to JAX | Awareness only | None | Learn only | Skip for now | Skip for now |

### Phase 04 · Computer vision · 28 lessons

One group matters to Gremlin: reading CVs, portfolios and documents. Everything else waits for a customer signal.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| OCR and document understanding, vision-language models, open-vocabulary CLIP, image retrieval and metric learning | A document-ingestion component for PDF CVs, portfolios and design work samples | EM §3 model calls and structured output | Component work order | Core (OCR), When needed (rest) | Core |
| Image fundamentals, convolutions from scratch, CNNs from LeNet to ResNet, image classification, transfer learning, vision transformers, self-supervised vision | Vision literacy | None | Learn only | Learn only | Learn only |
| Object detection (YOLO), semantic segmentation (U-Net), instance segmentation (Mask R-CNN), keypoints and pose, multi-object tracking, monocular depth, SAM 3 open-vocabulary segmentation, real-time edge, video understanding, vision pipeline capstone | Nothing yet | None | Option: intake register only | Skip for now | When needed |
| GANs, diffusion, Stable Diffusion, diffusion transformers and rectified flow, 3D vision and NeRF, 3D Gaussian splatting, world models and video diffusion | Nothing yet | None | Option: intake register only | Skip for now | When needed |

### Phase 05 · NLP, foundations to advanced · 29 lessons

This is the second most important phase for Gremlin after Phase 11: job descriptions and CVs are text.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Text processing, bag-of-words and TF-IDF, word2vec, GloVe and fastText, subword tokenization, embedding models deep dive | The lexical and dense halves of hybrid search | EM §3 retrieval | Component work order | Core | Core |
| Information retrieval and search, chunking strategies for RAG, question answering, text summarization | The retrieval library over roles, rubrics and hiring rules | EM §3 retrieval; §4 recall@k | Component work order; G3, G4 | Core | Core |
| Named entity recognition, POS tagging and parsing, coreference resolution, entity linking, relation extraction and knowledge graphs | Skill and entity extraction from JDs and CVs into typed schemas; the roles-to-skills graph | EM §3 structured output; the knowledge manual's typing table | Component work order (CMP-001 parser) | Core | Core |
| Structured outputs and constrained decoding | Schemas at every model boundary | EM §3 structured output | Every component card | Core | Core |
| NLI and textual entailment | A check that each claim in an assessment is supported by its quote | EM §3 (quotes checked by code) | Component work order | When needed | Core |
| LLM evaluation frameworks, long-context evaluation | Eval harness design | EM §4 | ENG-9.2 and ENG-9.3 | Core | Core |
| Sentiment analysis, multilingual NLP, chatbots from rules to neural, dialogue state tracking | A candidate-facing assistant; non-English markets | EM §3 | Option: promoted only with demand | When needed | Core |
| CNNs and RNNs for text, sequence-to-sequence, attention mechanism, machine translation, text generation before transformers, topic modeling | Historical grounding for Phase 07 | None | Learn only | Learn only | Learn only |

### Phase 06 · Speech and audio · 17 lessons

The whole phase is an Option: an AI-run spoken screen or interview. It enters through intake and is built only when customers ask for it.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Audio fundamentals, spectrograms and mel features, audio classification, speech recognition (ASR), Whisper architecture and fine-tuning, voice activity detection and turn-taking, real-time audio processing, voice assistant pipeline, streaming speech-to-speech, text-to-speech, audio language models, audio evaluation metrics | A spoken-assessment product, if promoted | EM §5 latency; §6 consent and personal data | Option, then a Product work order through the full path | When needed | When needed |
| Speaker recognition and verification, anti-spoofing and audio watermarking | Candidate identity and anti-cheating checks in spoken assessments | EM §6 | A Component inside the spoken product | When needed | When needed |
| Voice cloning and conversion, music generation, neural audio codecs | Nothing | None | None | Skip for now | Skip for now |

### Phase 07 · Transformers deep dive · 16 lessons

The entire phase is Learn, and it is essential: you can't make sound model, cost or latency decisions without it.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Why transformers, self-attention from scratch, multi-head attention, positional encoding, full transformer, attention variants, build-a-transformer capstone | A from-scratch transformer in `genesis/` | None (lab code) | Learn: Research work order, exit test | Core (learn) | Core (learn) |
| BERT and masked language modeling, GPT and causal language modeling, T5 and BART encoder–decoders | Judgement on when a small encoder model beats an LLM for classification or embeddings | EM §3 (performer choice); §5 cost levers | Learn; applied in the baseline (OPS-04) | Core (learn) | Core (learn) |
| Mixture of experts, KV cache and flash attention, scaling laws, speculative decoding | The cost and latency intuition behind model choice | EM §5 | Learn; applied in model changes (ENG-10.1) | Core (learn) | Core (learn) |
| Vision transformers, audio transformers and Whisper | Background for Phases 04, 06 and 12 | None | Learn only | Learn only | Learn only |

### Phase 08 · Generative AI · 15 lessons

Image, video, audio and 3D generation sit outside a hiring product. Nothing here is built until a customer signal says otherwise.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Generative models taxonomy and history, autoencoders and VAEs, GANs, conditional GANs and pix2pix, StyleGAN, DDPM diffusion from scratch, latent diffusion, ControlNet and LoRA conditioning, inpainting and editing, video generation, audio generation, 3D generation, flow matching, visual autoregressive models | Nothing | None | Option: intake register only | Skip for now | When needed |
| Evaluation with FID and CLIP score | The general lesson that generated output needs its own metrics | EM §4 | Learn only | Learn only | When needed |

### Phase 09 · Reinforcement learning · 12 lessons

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| MDPs, states, actions and rewards; dynamic programming; Monte Carlo methods; Q-learning and SARSA; DQN; policy gradients (REINFORCE); actor–critic (A2C, A3C); PPO | The foundation for preference tuning | None | Learn: Research work order | Learn only | Learn only |
| Reward modeling and RLHF | Background for Phase 10 adaptation; insight into how judges can be gamed | EM §4 judges | Learn | Core (learn) | Core (learn) |
| Multi-agent RL, sim-to-real transfer, RL for games | Nothing | None | None | Skip for now | Skip for now |

### Phase 10 · LLMs from scratch · 24 lessons

You build a model once to understand it. After that, the only parts the company uses are adaptation, evaluation and inference efficiency.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Tokenizers, building a tokenizer, data pipelines, pre-training a mini GPT, building a complete LLM pipeline | A small GPT trained in `genesis/` | None (lab code) | Learn: Research work order, exit test | Core (learn) | Core (learn) |
| Evaluation | Model-level eval methods inside the harness | EM §4 | ENG-9.2 and ENG-9.3 | Core | Core |
| Instruction tuning (SFT), DPO, RLHF, constitutional AI and self-improvement | A small adapted model for one high-volume Gremlin step, if it beats the prompted baseline | EM §5 cost levers; §4 against the prompted baseline | Component work order through G5 | When needed | When needed |
| Quantization, inference optimization, speculative decoding, speculative decoding with EAGLE-3, async Hogwild inference, gradient checkpointing | Self-hosting efficiency, if self-hosting is chosen | EM §5 | Only after a self-hosting decision record | When needed | When needed |
| Scaling and distributed training, DualPipe parallelism, open-model architecture walkthroughs, DeepSeek-V3 walkthrough, Jamba hybrid SSM–transformer, differential attention v2, native sparse attention, multi-token prediction | Paper-reading thread material | None | Learn only (weekly paper notes) | Learn only | Learn only |

### Phase 11 · LLM engineering · 17 lessons

This phase is the product's engine room. Every lesson becomes a company component, and together they are the first Gremlin feature.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Prompt engineering, few-shot and chain of thought, structured outputs | Prompt files and schemas for the parser, rubric builder and task drafter (CMP-001 to CMP-003) | EM §3 model calls and structured output | Component work orders; G4 | Core | Core |
| Embeddings, RAG, advanced RAG, context engineering | Retrieval over the rubric and hiring-rules knowledge base | EM §3 retrieval, context and memory | Component work order; G3, G4 | Core | Core |
| Function calling, Model Context Protocol | Tool library and the Gremlin MCP server | EM §3 tools | Component work order | Core | Core |
| Evaluation | The eval harness and the first golden set | EM §4 | ENG-9.2 and ENG-9.3, gate G3 | Core | Core |
| Caching and cost, prompt caching | Caching and cost accounting inside the gateway | EM §5 gateway and cost levers | Component work order | Core | Core |
| Guardrails | The first safety layer | EM §6 | Component work order; red-team at G5 | Core | Core |
| Production app | The first shipped Gremlin feature, end to end | EM §9 definition of done | Product work order: the full path to G5 and G6 | Core | Core |
| Fine-tuning with LoRA | The adaptation option | EM §5 cost levers | When a decision record calls for it | When needed | When needed |
| LangGraph state machines, agent framework trade-offs | The choice of orchestration framework, made after a bake-off on your own eval | EM laws 9 and 10; §3 workflows | A decision record (DEC) | Core | Core |

### Phase 12 · Multimodal AI · 25 lessons

Gremlin needs multimodal input when the work sample isn't text: portfolios, slides, designs, work done inside an app. The model-architecture lessons are Learn only.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Document and diagram understanding, ColPali vision-native RAG, multimodal RAG across modalities | Assessment of portfolios, slide decks and design submissions | EM §3 retrieval and structured output | Component work order when a design or product role is in scope | When needed | Core |
| Multimodal agents and computer use | Watching and grading work a candidate does inside a real tool | EM §3 agents; §6 least privilege | Component work order | When needed | When needed |
| Video–language temporal grounding, long video at million-token scale | Review of recorded work-sample sessions | EM §5 cost; §6 consent | Option: intake register | Skip for now | When needed |
| Audio–language from Whisper to AF3, omni models (thinker–talker) | Feeds a spoken-assessment product (Phase 06) | EM §5 latency | Option | Skip for now | When needed |
| ViT patch tokens, CLIP contrastive pre-training, BLIP-2 Q-Former, Flamingo gated cross-attention, LLaVA visual instruction tuning, any-resolution patch-n-pack, open-weight VLM recipes, LLaVA-OneVision, Qwen-VL family, InternVL3, Chameleon early fusion, Emu3, Transfusion, Show-o, Janus-Pro, MIO any-to-any streaming | Model literacy for choosing a vision–language model | None | Learn only | Learn only | Learn only |
| Embodied VLAs (OpenVLA, π0, GR00T) | Nothing | None | None | Skip for now | Skip for now |

### Phase 13 · Tools and protocols · 45 lessons

The tool and MCP lessons are core: they define how Gremlin plugs into a customer's hiring stack. A 14-lesson reverse-engineering track sits outside the company's focus.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| The tool interface, function calling deep dive, parallel and streaming tool calls, structured output, tool schema design | The company's tool library standard | EM §3 tools | Component work order | Core | Core |
| MCP fundamentals, building an MCP server, building an MCP client, MCP transports, resources and prompts, sampling, roots and elicitation, async tasks, MCP apps, tool contracts and content, reliability, cancellation and flow control, conformance, versioning and operations | The Gremlin MCP server, exposing roles, rubrics, assessments and ATS data | EM §3 tools; §7 release | Component work order with a card | Core | Core |
| MCP security against tool poisoning, OAuth 2.1, production auth, gateways and registries, registry supply chain and drift | Security for anything customers connect to | EM §6 | Red-team at G5; dependency checks in CI | Core | Core |
| OpenTelemetry for GenAI | The trace schema | EM §5 observability | Built into the gateway | Core | Core |
| LLM routing layer | Small-to-large routing inside the gateway | EM §5 cost levers | Component work order | Core | Core |
| Skills and agent SDKs, skill discovery and progressive disclosure, skill invocation and routing, skill permissions, sandboxes and trust, skill evals, packaging and portability, tool-ecosystem capstone | Assessor procedures packaged as versioned, evaluated skills | EM §3 workflows and agents; §4 | Component work order | When needed | Core |
| A2A protocol | Agent-to-agent interoperability with other vendors | EM §3 tools | Option | Learn only | When needed |
| Program anatomy and ELF from scratch, disassembly and control flow, lifting to pseudocode, evidence, confidence and unknowns, rebuild and prove equal, the reverse-engineering landscape, calling conventions and stack frames, compiler idioms and optimization, linking, loading and stripped binaries, recovering data and types, dynamic analysis of your own program, bytecode and managed formats, binary diffing and symbolic execution, AI-assisted reverse engineering | Nothing for Gremlin. Borrow one idea: every assessment claim carries evidence, a confidence and its unknowns | EM §3 structured output (the borrowed idea only) | None | Skip for now | Skip for now |

### Phase 14 · Agent engineering · 54 lessons

The largest phase holds three things: agent architecture, a workbench for building with coding agents, and a product-discovery track that is the SOP manual's S1 and S2 (OPS-03, OPS-04) taught as lessons.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| The agent loop, tool use and function calling, Anthropic workflow patterns, orchestration patterns | The assessor workflow, and the agent loop if one is needed | EM §3 workflows and agents | Component work order; G4 | Core | Core |
| ReWOO plan-and-execute, Reflexion, tree of thoughts and LATS, self-refine and critic, HTN and evolutionary planning, multi-agent debate | Patterns to try only when the eval shows a ceiling (self-refine and critic first) | EM law 9 | Learn, then an experiment logged in the registry | When needed | When needed |
| MemGPT virtual context, memory blocks and sleep-time compute, Mem0 hybrid memory, Voyager skill libraries | Hiring-manager memory across roles and assessments | EM §3 context and memory | Component work order | When needed | When needed |
| LangGraph, AutoGen actor model, CrewAI crews, OpenAI Agents SDK, Claude Agent SDK, Agno and Mastra, production runtimes | One runtime, chosen by a bake-off on your own eval | EM laws 9 and 10 | A decision record (DEC) | Core | Core |
| SWE-bench and GAIA, WebArena and OSWorld, eval-driven agent development | The agent eval suite: success rate, steps and cost per run | EM §4 | ENG-9.2 and ENG-9.3, gate G3 | Core | Core |
| OpenTelemetry GenAI conventions, agent observability platforms | Step-level agent traces | EM §5 observability | Built into the runtime | Core | Core |
| Agentic failure modes, prompt injection defense | Failure taxonomy and injection fixtures | EM §6; §4 rule 1 | OPS-07 fixtures, ENG-11.3 red-team | Core | Core |
| Computer-use agents | Grading work done inside real tools (with Phase 12) | EM §3 agents; §6 | Component work order | When needed | When needed |
| Voice agents with Pipecat and LiveKit | A spoken-interview agent (with Phase 06) | EM §5 latency | Option | Skip for now | When needed |
| Agent workbench: why models fail, minimal workbench, instructions as executable constraints, repo memory and state, initialization scripts, scope contracts, runtime feedback loops, verification gates, reviewer agent, multi-session handoff, workbench for real repos, workbench capstone | Your coding-agent workbench for building the company: repo instructions, hooks, gates, reviewer agent. This is how one person ships like a team | EM §7 review and CI | Internal Component work order, done early | Core | Core |
| Frame the task before code, plan from evidence, delegate with isolation, turn feedback into system, outcomes before output, discover the real workflow, map assumptions and risk, choose the smallest testable slice, write specifications that preserve judgment, design success metrics, prototype, pilot or production, build the feedback ratchet | The SOP manual's Discovery and Specification stages, as skills | Work-order headings 1 to 9 (SOP Part 0) | OPS-03, OPS-04; gates G1, G2 | Core | Core |

### Phase 15 · Autonomous systems · 22 lessons

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Durable execution, cost governors, kill switches and canaries, propose-then-commit, checkpoints and rollback | Production controls: budgets, kill switches, model-proposes-code-commits, rollback | EM §5 gateway and degraded modes; §7 release; law 7 | ENG-10.4, ENG-10.6 | Core | Core |
| Coding agent landscape, Claude Code permission modes | Your own development setup and its safety settings | EM §7 | Part of the workbench work order | Core | Core |
| Browser agents | Grading web-based work samples (with Phase 12) | EM §3 agents; §6 | Component work order | When needed | When needed |
| Constitutional AI, Llama Guard | Guardrail classifiers for candidate-facing text | EM §6 | Component work order | When needed | Core |
| Long-horizon agents, STaR-family reasoning, AlphaEvolve evolutionary coding, Darwin Gödel Machine, AI Scientist v2, automated alignment research, recursive self-improvement, bounded self-improvement | Research literacy | None | Learn only (paper notes) | Learn only | Learn only |
| Anthropic RSP, OpenAI Preparedness and DeepMind Frontier Safety Framework, METR external evaluation, CAIS and CAISI societal risk | Context on how frontier labs govern risk | None | Learn only | Learn only | Learn only |

### Phase 16 · Multi-agent and swarms · 25 lessons

Multi-agent systems are built only after a single agent has hit a measured ceiling. The one early use is a panel of judges for high-stakes scores.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Society of mind and debate, voting and debate topology, consensus and Byzantine fault tolerance | A panel of independent judges for high-stakes scores; disagreement routes to a human | EM §4 rule 4 (judges) | Component work order; G3 agreement check | When needed | When needed |
| Why multi-agent, the primitive model, supervisor and orchestrator pattern, hierarchical architecture, role specialization, handoffs and routines, parallel swarm networks, group chat and speaker selection | Multi-agent orchestration, once a single agent's eval shows a ceiling | EM law 9; §3 agents | Experiment, then a Component work order | When needed | When needed |
| Production scaling with queues and checkpoints, MAST failure modes and groupthink, coordination benchmarks, 2026 state-of-the-art case studies | Operating multi-agent systems safely | EM §5, §4 | With the above | When needed | When needed |
| Negotiation and bargaining, generative agents simulation, theory of mind and coordination | Simulated candidates for stress-testing assessments, flagged as synthetic | EM §4 rule 2 (synthetic data caveat) | Option | Learn only | Learn only |
| Communication protocols, FIPA ACL heritage, A2A protocol, shared memory and blackboard | Protocol literacy | None | Learn only | Learn only | Learn only |
| Swarm optimization (PSO, ACO), multi-agent RL (MADDPG, QMIX, MAPPO), agent economies | Nothing | None | None | Skip for now | Skip for now |

### Phase 17 · Infrastructure and production · 29 lessons

The managed-platform half is core from the first launch. The self-hosting half waits for a decision record backed by volume.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Managed LLM platforms, inference platform economics, FinOps for LLMs, batch APIs, model routing, AI gateways, prompt and semantic caching | The model gateway and the cost model | EM §5 gateway and cost levers | Component work order; work-order heading 13; monthly review | Core | Core |
| LLM observability, inference metrics and goodput, load testing LLM APIs, SRE for AI, chaos engineering for LLMs | Dashboards, SLOs, load tests and incident drills | EM §5 observability | ENG-10.4, ENG-10.6; G6 | Core | Core |
| Shadow, canary and progressive delivery; A/B testing LLM features | The release path | EM §7 release | ENG-10.4, gate G6 | Core | Core |
| Security, secrets and audit; compliance frameworks | The security baseline and compliance file | EM §6 | G5; compliance (work-order heading 14) | Core | Core |
| Model demo interfaces | Pilot demos for discovery interviews | None | OPS-03 | Core | Core |
| vLLM serving internals, SGLang RadixAttention, TensorRT-LLM on Blackwell, EAGLE-3 speculative decoding, production quantization, cold-start mitigation, multi-region KV locality, edge inference, disaggregated prefill and decode, vLLM production stack with LMCache, GPU autoscaling on Kubernetes, self-hosted serving selection | A self-hosted inference stack | EM §5 (last cost lever) | Only after a self-hosting decision record | When needed | When needed |

### Phase 18 · Ethics, safety and alignment · 30 lessons

For a hiring product, fairness, regulation and injection defense are core requirements, not electives. The frontier-alignment research is Learn only.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| Bias and representational harm; fairness criteria (group, individual, counterfactual) | Subgroup metrics and fairness tests on every assessment | EM §4 rule 6; §6 unfair scoring | A gate condition at G5 | Core | When needed |
| Regulatory frameworks (EU, US, UK, Korea), model, system and dataset cards, data provenance and training governance, differential privacy | The compliance file; component cards that double as system cards; the data register | EM §6 compliance | Work-order heading 14; the data register | Core | Core |
| Indirect prompt injection, automated red-teaming (PAIR), red-team tooling (garak, Llama Guard, PyRIT), many-shot jailbreaking, ASCII-art and visual jailbreaks, EchoLeak and CVEs for AI, moderation systems | The red-team suite run before every ship decision | EM §6 | ENG-11.3; G5 | Core | Core |
| Reward hacking and Goodhart's law, sycophancy and RLHF amplification | Defenses against candidates gaming the rubric and judges flattering the output | EM §4 judges; §6 | Fixtures at OPS-07; judge checks at G3 | Core | When needed |
| Instruction-following as an alignment signal, the DPO family, constitutional AI and RLAIF | Background for Phase 10 adaptation | None | Learn | Learn only | Learn only |
| Mesa-optimization and deceptive alignment, sleeper agents, in-context scheming, alignment faking, AI control and subversion, scalable oversight and weak-to-strong, WMDP dual-use evaluation, frontier safety frameworks, model welfare research, the alignment research ecosystem, dual-use risk (cyber, bio, chem, nuclear), watermarking (SynthID, Stable Signature, C2PA) | Safety literacy | None | Learn only | Learn only | Learn only |

### Phase 19 · Capstone projects · 85 lessons

The phase has 17 standalone projects and 68 build-from-scratch steps in nine tracks. The four tracks marked Core become the company's own platform; the projects map onto Gremlin products or internal tools.

| Lessons | Becomes in the company | Engineering standard | Operating route | Gremlin | Client work |
| --- | --- | --- | --- | --- | --- |
| **Agent harness track (10):** loop contract, tool registry and schema validation, JSON-RPC stdio transport, function-call dispatcher, plan–execute control flow, verification gates and observation budget, sandbox runner with denylist, eval harness with fixture tasks, OpenTelemetry traces, end-to-end coding task demo | The company's own agent runtime ("you own the loop") | EM §3 agents; §5; §6 | Component work order | Core | Core |
| **RAG track (6):** advanced chunking, hybrid BM25 and dense retrieval, cross-encoder reranker, query rewriting with HyDE, RAG eval (precision and recall), end-to-end RAG system | The retrieval library | EM §3 retrieval; §4 | Component work order | Core | Core |
| **Eval track (6):** task spec format, classical metrics, code-execution metric, perplexity and calibration, leaderboard aggregation, end-to-end eval runner | The eval runner; the code-execution metric grades engineering candidates' work | EM §4 | ENG-9.2 and ENG-9.3 | Core | Core |
| **Safety track (6):** jailbreak taxonomy, prompt-injection detector, refusal evaluation, content classifier integration, constitutional rules engine, end-to-end safety gate | The safety gate in front of every model call that touches candidate input | EM §6 | G5 | Core | Core |
| **GPT-from-scratch track (12):** BPE tokenizer, tokenized dataset with sliding window, token and positional embeddings, multi-head self-attention, transformer block, GPT assembly, training loop and eval, loading pretrained weights, classifier fine-tuning, instruction tuning (SFT), DPO from scratch, eval pipeline | Lab code; the classifier fine-tuning, SFT and DPO steps feed the adaptation option | None (lab), EM §5 (adaptation) | Learn; Component work order when adaptation is chosen | Core (learn) | Core (learn) |
| **Research-agent track (8):** hypothesis generator, literature retrieval, experiment runner, result evaluator, paper writer, critic loop, iteration scheduler, end-to-end research demo | An internal research agent for intake scanning and the weekly paper thread | EM §3 agents | Internal Component work order | When needed | When needed |
| **Pretraining-infrastructure track (8):** large corpus downloader, HDF5 tokenized corpus, cosine LR with warmup, gradient clipping and mixed precision, gradient accumulation, checkpoint save and resume, distributed FSDP and DDP, lm-eval-harness | Training literacy | None | Learn only | Learn only | Learn only |
| **Distributed track (6):** collective operations from scratch, data-parallel DDP, ZeRO parameter sharding, pipeline parallelism, sharded checkpoint resume, end-to-end distributed training | Training literacy | None | Learn only | Skip for now | Skip for now |
| **Vision–language track (6):** vision encoder patches, ViT transformer, projection layer for modality alignment, cross-attention fusion, vision–language pre-training, multimodal eval | Model literacy for Phase 12 choices | None | Learn only | Skip for now | Skip for now |
| **Projects mapped to Gremlin:** multimodal document QA (CV and portfolio reading), production RAG chatbot (hiring-manager assistant over rubrics), LLM observability dashboard, MCP server with registry, constitutional safety harness | Gremlin components and features | EM §3 to §6 | Component and Feature work orders | Core | Core |
| **Projects mapped to engineering-role assessment:** terminal-native coding agent, GitHub issue-to-PR agent, code migration agent, RAG over a codebase, multi-agent software team | A sandboxed grader for engineering candidates' code work samples; also your own dev tools | EM §3 agents; §6 sandboxing; §4 code-exec metric | Product work order when engineering roles are in scope | When needed | When needed |
| **Projects mapped to internal tools:** autonomous research agent, DevOps troubleshooting agent, end-to-end fine-tuning pipeline | Research support, incident diagnosis (ENG-10.6), the adaptation pipeline | EM §3, §5 | Internal Component work orders | When needed | When needed |
| **Projects parked:** realtime voice assistant, video understanding pipeline, speculative decoding server, personal AI tutor | Options for spoken and recorded assessments; the tutor doubles as your own study aid | EM §5 | Option: intake register | Skip for now | When needed |

## Where these lessons ship

This map is training material. What the lessons become (the product lines, products versus services, the two flows and the build order) is set in Part C of [AI Engineering — Standard Operating Procedures](sop.md). Use the Gremlin column when training for product work and the Client work column when training for engagements.

## Sources

- *AI Engineering from Scratch*, the 542 lessons in 20 phases mapped here: github.com/rohitg00/ai-engineering-from-scratch, MIT licence, read at commit 765c686 (5 Dec 2026). Lesson names and summaries come from each lesson's `docs/en.md`.
- The firm's own manuals: The AI Engineering Manual (EM) and AI Engineering — Standard Operating Procedures (OPS and ENG numbers; its Part 0 replaced the former Operating Manual).
- EU AI Act (Regulation (EU) 2024/1689): Annex III lists employment and recruitment systems as high-risk; Article 5 prohibits emotion recognition in the workplace. The application date for high-risk obligations has been subject to a proposed delay; check the current date before relying on it.
- GDPR Article 22: limits on decisions based solely on automated processing with legal or similarly significant effects.
- Demand claims in the product-lines table (SOP Part C) are hypotheses, not research findings. They are tested through OPS-03 and OPS-11.

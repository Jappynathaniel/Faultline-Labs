<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 4 · Compute decides the design

*Find your hardware first. It decides which model you can run, how long each answer takes, how many test rounds fit in a day, and therefore how good the product can get by the deadline.*

**Prince's note.** Do the arithmetic before you design. Worked example: if your machine reads prompts at 30 tokens per second, a 3,000-token prompt takes 100 seconds before the first word appears. A 30-question test round then takes about an hour, so a working day fits about 8 improvement rounds. An API or a mid-range GPU reading thousands of tokens per second fits 50 or more. Time one real call on day one (below) and put your own numbers into this sum. **The number of improvement rounds you can afford decides how good the product gets.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Parameters (7B, 70B)** | The numbers inside a model. "7B" means 7 billion | More parameters: smarter, but bigger and slower |
| **Precision: FP16, INT8, Q4** | How many bytes each parameter takes: 2, 1, or about half | Fewer bytes means a smaller, faster model, with a little lost quality |
| **Quantization** | Shrinking a model to fewer bytes per parameter | How a 7B model fits on a laptop |
| **GGUF, AWQ, GPTQ** | File formats for shrunk models. GGUF runs on CPUs and small GPUs (llama.cpp, Ollama); AWQ and GPTQ run on server GPUs (vLLM) | Pick the format your runtime runs fast |
| **VRAM / RAM** | Memory on the graphics card / the computer's main memory | The model and its working memory must fit |
| **Memory bandwidth** | How fast memory can be read, in GB per second | **Sets the ceiling on how fast words come out** |
| **Prefill** | The model reading your whole prompt before it writes | Long prompts are slow to start, especially on a CPU |
| **Decode** | The model writing its answer, one token at a time | Long answers are slow to finish |
| **KV cache** | The model's working memory for the text so far. It grows with every token | Long contexts and many users eat memory |
| **TTFT** | Time to first token: how long until the first word appears | What a waiting person feels |
| **TPOT** | Time per output token, after the first | Speed of writing |
| **Throughput / goodput** | Tokens per second across all users / the share of requests that meet every speed target | Throughput shows efficiency; goodput shows whether users are served |
| **Runtime / serving engine** | The program that runs the model: llama.cpp, Ollama, vLLM, SGLang, TensorRT-LLM | Each fits a different tier |
| **Batching** | Serving many requests together | More users per GPU; doesn't speed up one request |
| **LoRA / QLoRA** | Cheap fine-tuning that trains a small add-on instead of the whole model. QLoRA does it on a shrunk model | Fine-tuning on a small GPU |

## Three formulas worth memorising

1. **Model memory = parameters × bytes per parameter.**
   - FP16 uses 2 bytes, INT8 1 byte, Q4 about 0.5–0.57 bytes.
   - Example: a 7B model at Q4 is about 3.5–4.7 GB, and a 70B at Q4 is about 35–40 GB. *(Source: AIEFS quantization, edge-inference.)*
2. **Working memory (KV cache) per token = 2 × layers × KV heads × head size × 2 bytes.**
   - For an 8B model (32 layers, 8 KV heads, head size 128) that's about **128 KB per token**.
   - So 4K tokens take about 0.5 GB, 32K about 4 GB, and 128K about 16 GB, **for each user at once**. *(Formula: AIEFS inference-optimization. The worked numbers are derived.)*
3. **Top writing speed ≈ memory bandwidth ÷ model size.**
   - Example: a 3.5 GB model on 50 GB/s laptop RAM writes at most about 14 tokens/s.
   - The same model on 3 TB/s datacenter memory writes up to about 830 tokens/s. *(Source: AIEFS 12-edge-inference.)*

**Total memory needed = model + working memory + about 10–20% extra for the runtime.** "My model is 4 GB" is the most common sizing mistake: at production load, working memory can be 10–30 GB.

## Your tier: what to run and what to expect

| Tier | Largest practical model | Runtime | Speed to expect | Keep context at | Fine-tuning |
|---|---|---|---|---|---|
| **A · CPU only**<br>4–16 cores, 16–32 GB RAM | 3–8B at Q4 (GGUF) | llama.cpp (fastest on CPU); Ollama is 15–30% slower but easy | A few to about 15 tokens/s for writing. **Reading the prompt is the slow part:** a 3,000-token prompt can take a minute or more on 4 cores | 2–4K tokens | No |
| **B · Small GPU**<br>4–8 GB VRAM (e.g. RTX 3050/3060 laptop) | 3–8B at Q4, fully on the GPU (`-ngl 99`) | llama.cpp or Ollama | Typically 5–20× faster than CPU for the same model (derived from bandwidth) | 4–8K tokens | QLoRA of a 7B needs about 6 GB |
| **C · Large consumer GPU**<br>12–24 GB (3090/4090) | 7–8B at full FP16, or up to about 30B at INT4 | vLLM for 10–100 users; llama.cpp for one | Hundreds of tokens/s across users | 8–32K tokens | LoRA of a 7B needs about 18 GB |
| **D · Datacenter GPU**<br>A100/H100, 40–80 GB | 70B at INT4/FP8 | vLLM by default; SGLang for agents, RAG and shared prefixes | Llama-3-70B on an A100: 38 tokens/s at FP16, 75 at AWQ. An H100 serves 2,000+ tokens/s in total | 32–128K tokens | Full fine-tune of an 8B needs about 56 GB |
| **E · Hosted API** | Frontier models | The provider's | TTFT under 1 s; specialist hosts (Groq, Cerebras) write 5–10× faster | As the provider allows; pay per token | Provider fine-tuning |

Sources: AIEFS quantization, edge-inference, serving-engines-compared, vllm-serving, lora-fine-tuning, 28-self-hosted-serving-selection. Rows A–C partly derived from the bandwidth formula.

### The decision in four questions
1. **Must the data stay on your machine** (privacy, a client contract)? If yes, self-host: tier A–D. If no, start with an API (tier E). It's the fastest way to learn whether the product works.
2. **How long may one answer take?** Write the number down, then do the one-call timing test below. If the target needs a GPU, get one before the build, not after.
3. **How many test rounds do you need?** About 10 improvement rounds of 30–50 questions is typical. Round time × 10 must fit your deadline.
4. **How many users at once?** One user: llama.cpp or Ollama. Ten or more: vLLM on a GPU, or an API.

### The one-call timing test (day one, 10 minutes)
1. Run the candidate model on your hardware with your real prompt size. Count system prompt + passages + question.
2. Record TTFT, total time and peak memory.
3. Multiply by your eval set size to get **minutes per test round**.
4. If a round takes more than about 15 minutes, change something before you design anything else:
   - a smaller model;
   - fewer or shorter passages;
   - a GPU;
   - an API for development, with a local model later.

## Latency levers, strongest first
| Lever | Effect | Use when |
|---|---|---|
| Smaller model | Speed scales with 1 ÷ model size. A 70B is 3–5× slower than an 8B | The eval shows the small one is good enough |
| Shorter output | Total time = TTFT + TPOT × output tokens. Above about 500 output tokens, writing time dominates | Always cap output; ask for short structured answers |
| Shorter prompt | Prompt reading (prefill) sets TTFT. It dominates on a CPU | Fewer, tighter passages; no padding |
| Quantization | About 2× faster: Llama-3-70B goes from 38 to 75 tokens/s at AWQ | Always for self-hosting. Keep FP8/BF16 for heavy maths and reasoning, since INT4 loses 3–5 points on maths |
| Speculative decoding | 1.8–6.5× faster writing, with identical output | Long outputs and few users. Not for outputs under 50 tokens or models under 3B |
| Caching | A shared-prefix cache reads prompts up to 40× faster; a cache hit skips the model entirely | Repeated system prompts and documents. **Put the stable text first** |
| Batching | More users per GPU; no faster per request | Many users |
| Routing | Easy questions go to a small model | Most requests are easy |

Source: AIEFS 08-inference-metrics-goodput, quantization, speculative-decoding, serving-engines-compared, llm-cost-caching. The ranking is our synthesis.

## Cost rules
- **API or self-host:** a rented GPU beats per-token APIs only above about **30% steady use**. Below that, pay per token. Self-host for data residency, a custom fine-tune, steady high volume, or a model no host offers. *(AIEFS 02-inference-platform-economics.)*
- **Prompt caching:**
  - A cached read costs about 10% of normal input with Anthropic, and about 50% with OpenAI.
  - Cache a block you reuse 3 or more times within the cache lifetime.
  - Keep dates and request ids out of the cached prefix. In one case, moving them out raised the hit rate from 7% to 74%.
- **Batch APIs** cost about half. Use them for evals and nightly jobs.
- **Routing** small/large saves 40–70%. If more than 30% of requests escalate, the router sends too much to the small model.
- **Measure cost per solved task,** not per million tokens.

## Fine-tuning: last, not first
**Order: prompt → retrieval (RAG) → fine-tune.**

Don't fine-tune:
- to teach facts (use RAG);
- with fewer than 500 good examples;
- when a better prompt already works.

**To prove it helped:** compare base + prompt against base + LoRA on 200+ held-out examples.

**Starting settings:**

| Setting | Value |
|---|---|
| LoRA rank r | 16 (32 for code and maths) |
| alpha | 32 |
| Learning rate | 2e-4 for QLoRA, 5e-5 for LoRA |
| Epochs | 1–3 |

*(AIEFS lora-fine-tuning.)*

## Measuring speed properly
- Report **p50, p90 and p99, never the mean.** A mean of 9 ms can hide a p99 of 65 ms.
- **Consumer chat targets** for a big model:

  | Measure (p99) | Target |
  |---|---|
  | TTFT | ≤ 0.8 s |
  | TPOT | ≤ 25 ms |
  | Total | ≤ 3 s |

  For background or document-processing tools, set your own target, and set it before the build.
- **Load testing:** run at 2× the expected peak.
  - **Vary the prompts:** identical prompts hit the cache and lie. A test that "held 500 users" failed at 200 in production.
  - **Run four patterns:**
    - steady, 30–60 minutes;
    - ramp;
    - spike, 3–10× for 2 minutes;
    - soak, 4–8 hours.
- **Health checks:** a `/health` that returns 200 doesn't prove the model works. Check readiness with one real request.

*(AIEFS 08-inference-metrics-goodput, inference-load-testing, vllm-serving.)*

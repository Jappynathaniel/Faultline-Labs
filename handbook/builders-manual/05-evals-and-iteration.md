# Part 5 · Evaluation and iteration: how a product gets good

*You can't improve what you don't measure, and you can't measure what you haven't looked at. This part is the loop that turns "it kind of works" into "it works, and here is the number".*

**Prince's note.** At NurtureBoss, a few hours of reading traces showed 3 failure types causing over 60% of failures, and fixing the top one took date handling from 33% to 95% *(Hamel Husain, Field Guide)*. At Honeycomb, three rounds of comparing an LLM judge with one expert's grades got agreement above 90%. Every authority agrees: **looking at real outputs is the highest-return activity in AI engineering.** *(Hamel Husain; Applied LLMs; Chip Huyen; Google Rules of ML)*

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Eval** | A repeatable test of output quality on fixed cases | The scoreboard |
| **Golden set** | Real questions with checked answers | What you score against |
| **Dev set / test set** | Dev: used while building, look as much as you like. Test: **locked**, used once at the end | If you tune on the test set, the result is meaningless |
| **Trace** | The full record of one request: input, passages, prompt, output, checks, time | What you read during error analysis |
| **Error analysis** | Reading traces, noting what went wrong, grouping and counting the failures | Tells you what to fix first |
| **Failure taxonomy** | The grouped list of failure types, with counts | 3 types often cause 60%+ of failures |
| **Assertion** | A code check on an output (has a citation, valid JSON, figure matches) | Cheap, instant, runs on every change |
| **LLM judge** | A model that grades outputs code can't grade | Only after it agrees with human grades |
| **Agreement / kappa** | How often two graders agree; kappa corrects for luck | A judge needs about 0.7+ kappa, or 90%+ agreement, on 50+ items |
| **Confidence interval (CI)** | The range the true score probably lies in | At n = 30, ±15–18 points: small differences are noise |
| **Paired comparison** | Two versions scored on the same cases | Removes luck from "is B better than A?" |
| **Replay** | Re-scoring saved model outputs after changing only the code around the model | Minutes instead of hours |
| **Slice** | Results for one subgroup: question type, document type, user group | Averages hide the weak group |
| **Baseline** | The simplest alternative: no AI, or naive AI | You must beat it, or the product isn't needed |

## The loop (run it every working day)
```text
1. RUN      the system on the dev set (or replay saved outputs if only code changed)
2. LOOK     read every failed trace; write one line per failure: what went wrong
3. GROUP    sort the lines into failure types; count them (a table is enough)
4. FIX      the biggest type first — in the cheapest place (see the symptom table)
5. TEST     add a fixture so that failure stays fixed; check that nothing good broke
6. MEASURE  re-run; compare paired with the last version; record in the experiment registry
   → repeat until the dev numbers meet the frozen targets; then run the locked test once
```

**Fix in the cheapest place first:**
1. data and parsing;
2. retrieval;
3. code checks and calculations;
4. prompt and examples;
5. model choice;
6. fine-tuning.

## Building the golden set
- **Real data first:** actual user questions, real documents, a public benchmark close to your users. Use synthetic data to fill gaps only.
- **Synthetic data the right way** *(Hamel)*:
  - Vary three things: the feature used, the scenario, and the user type.
  - Generate **inputs** only, never answers.
  - Check each one really triggers its scenario.
- **Size:**

  | Use | Cases | Notes |
  |---|---|---|
  | Working loop | 30–50 | A difference must be about 15 points to be clearly real |
  | Shipping decision | **200+** | About ±7–9 points of uncertainty |
  | Two close systems | 500+ | |
  | Under 100 cases | | Say so in every claim |

  At a 90% pass rate, the 95% CI is about ±19 points at 50 cases, ±12 at 100, ±9 at 200 and ±5 at 500. *(AIEFS llm-evaluation)*
- **Split before you build:**
  - dev: about 20%, for looking and tuning;
  - test: about 80%, locked by hash and run once.
  - Stratify, so both parts have every question type.
- **Never** put test items in prompts, examples or fixtures.

## Scoring: the cheapest scorer that measures what matters
1. **Exact or structured match:** IDs, labels, JSON fields.
2. **Code checks:**
   - numbers within tolerance (e.g. within 1%, or equal at the gold answer's rounding, accepting 12% and 0.12 as the same);
   - citations exist;
   - format is right.
3. **Comparison to a reference answer.**
4. **LLM judge:** for text that code can't score, only after validation.
5. **A person:** for the final say, and to validate judges.

**How to make an LLM judge trustworthy** *(Hamel; Applied LLMs; Eugene Yan)*:
- **One criterion per judge. Pass/fail with a written reason.** No 1–10 scales.
- Use a different model family from the system being judged: self-preference inflates scores by 10–25%.
- **Validate it:**
  1. A person grades 25–50 examples.
  2. Compare the judge's grades with the person's.
  3. Iterate the judge prompt, about 3 rounds, until agreement is above about 90% (kappa ≥ 0.7).
  4. Add the person's written critiques as examples in the judge prompt; this adds 15–20% agreement.
  - With rare failures, check precision and recall, not raw agreement.
- **Comparing two answers:** swap the order and run both; judges favour position and length.
- **A shortcut when you have code-gradable items:** mix them blind into the judge's sheet and measure its agreement with code. This is a useful proxy, not a full validation.

**What to measure (pick 1 primary + guardrails, frozen before the build):**

| Metric | Use |
|---|---|
| **Correct / all** (primary) | Abstentions count as not correct, so refusing everything scores 0 |
| **Confident-wrong / all** (guardrail) | Wrong with no warning: the most damaging failure |
| **Retrieval recall@5** (guardrail) | Measure retrieval separately, **before** answer quality *(Jason Liu)* |
| **Traceability** (guardrail) | Every shown claim verifiable |
| **p95 latency, cost per task** (guardrails) | Set before the build; check on day one (Part 4) |
| **Abstention rate** (report) | Too high is a failure too. Read the reasons |

**Never use generic scores** (a "helpfulness" score, BLEU/ROUGE, a public leaderboard) as your product metric. They don't track your users' problems.

## Reading the numbers honestly
- Every score carries **n and a 95% confidence interval** (Wilson for rates, bootstrap for differences).
- **Compare versions paired:** the same cases for both. A change is real when the interval of the difference excludes zero. If it doesn't, call it "a trend", not "better".
- **Slice:** report by question type and input type. Jason Liu's example: after onboarding one new client, "deadline" questions jumped from 2% to 80% of traffic. Only a per-topic view showed it. Weight topics by volume × dissatisfaction.
- **Count every trial.** If you tried 10 versions and report the best, say 10. The best of many on a small dev set is optimistic.
- **Check that the baseline is the baseline:** pin it with a test, because components you add can silently strengthen it.

## When a number is bad: symptom → likely cause → first fix
| Symptom | Likely cause | First fix (cheapest place) |
|---|---|---|
| Many refusals or abstentions | The checker is too literal, or retrieval misses | **Read the refusal reasons.** Snap near-verbatim quotes, accept equivalent number forms, let code win over model arithmetic (Part 3, Block 7). Check recall@5 |
| Confident wrong answers | Wrong passage, wrong row or year, model arithmetic, self-contradiction | Require quotes and code calculations, add a contradiction check, look at the retrieved pages for those cases |
| The right page isn't retrieved | Chunking, keyword misses, the section isn't searchable | Hybrid + rerank. **Router for known sections.** Plural and synonym matching. Contextual chunks |
| Right page retrieved, wrong answer | Too many passages, lost in the middle, the table hard to read | Fewer, tighter passages. Best passage first. Keep table columns (` \| `). Worked example in the prompt |
| Right on figures, weak on judgement | Judgement needs several facts and a decision | Named multi-step calculations, then the judgement. An example of the full chain |
| Fluctuates run to run | Temperature, unpinned model or data | Temperature 0, pin everything, run 3 times and report the spread |
| Good on dev, bad on test or users | Overfitting dev; dev not like real use | Bigger and more varied dev set. Fewer tuning rounds per case. A fresh slice of real traffic |
| Too slow | Prompt length on CPU, output length, model size | One-call timing test. Shorter prompt, cap output, smaller model or GPU (Part 4) |
| Too expensive | Long prompts, big model for easy cases | Prompt caching, routing small/large, batch API for offline work |
| A bigger model doesn't help | The bottleneck isn't the model | Error analysis again: it's usually retrieval, parsing or checks |
| A "fix" adds right answers **and** wrong ones | Loosened a safety check | Watch **both** numbers on every change. Keep the fix only if confident-wrong stays within its limit |

## Iterating fast
- **Build a viewer** *(Hamel)*: one page showing the question, passages, output, checks and gold for each case, with one-key labelling. Teams with one iterate about 10× faster, and it takes hours to build.
- **Replay before re-running.** If only code changed, re-score saved outputs (minutes instead of hours on slow hardware).
- **Run subsets:** iterate on the failing slice, then confirm on the full dev set.
- **Plan in experiments, not features** *(Hamel)*. Time-boxes:
  - about 2 weeks to check the data;
  - about 1 month to know if it's technically feasible;
  - about 6 weeks to a testable prototype.

## Gates: a failed gate is a to-do list
A gate checks the frozen targets. **A failed gate means: run the loop on what failed.** It doesn't mean stop.
- Targets don't move to make a gate pass. The product moves.
- Stopping is a deliberate decision by the accountable person, with evidence.
- **The locked test runs once, when dev meets every target.** Its result is the claim you make: on your resume, to a client, in a decision.

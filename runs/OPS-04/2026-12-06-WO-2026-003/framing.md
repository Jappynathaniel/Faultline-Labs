# OPS-04 step 1 · Framing page · WO-2026-003

**Problem.** Credit analysts pull figures and judgements out of 100–300-page filings by hand. Copying and arithmetic errors reach credit memos, and generic chatbots get these questions wrong without saying so. FinanceBench reports that GPT-4-Turbo with a shared retrieval store failed 81%.

**Product.** Give it a filing and a question. It returns an answer with the exact lines and page numbers it came from, and any arithmetic done by code from those lines. If it can't support an answer, it says so.

**Non-goals.**
- No credit decision, score or recommendation.
- Individuals are out of scope.
- Spreading whole statements into templates is out of scope.
- No forecasting.
- No multi-filing questions.

**Constraints.**
- Open-weight models on a 4-core CPU: $0 per request, nothing leaves the machine.
- Evaluation data is CC BY-NC (internal use only).
- No analyst interviews yet (G1 not passed).

**Definition of done (this work order).** A locked-test verdict against frozen thresholds, with confidence intervals and slices; component cards; the compliance file; a model card.

**Restated in two sentences** (test for step 1): "An analyst asks a question about one filing and gets a sourced, code-checked answer or an honest 'not found'. We'll know it works if at least 45% of analyst-written questions come back right and at most 20% come back wrong without a flag, on cases we never tuned on."

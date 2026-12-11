---
name: ml-model
description: Build, check or ship a machine-learning model. Use whenever the user trains, evaluates or asks about a predictive model or its results ("is my model ready to ship", "my AUC/accuracy is 0.99", "build a churn/fraud/forecast/recommendation/image model", "why does my model do worse in production"). Covers whether ML is needed, labels, leak-free splits, baselines, the model for each data type, metrics and thresholds, serving and drift.
---

# ML model: honest splits, strong baselines, simple first

**Output:** a tracked, reproducible model that beats the baselines on a leak-free test split, served with a fallback and monitored; results in `docs/build/LOG.md`.

## Steps
1. **Step 0** (`references/ai-09-machine-learning.md`): rules, an LLM, or a trained model? Say which and why.
2. **Task and metrics:** the prediction, the entity, the horizon, the decision it drives; offline, online, business and guardrail metrics; the minimum lift that justifies the model.
3. **Label and data:** exact label definition; check 100 labels by hand; label delay; every feature available at prediction time (point-in-time joins).
4. **Split** by time or group where needed; the newest period as test; locked.
5. **Leakage checklist** (`ai-09`): run it on every feature. A score that looks too good is a bug until proven otherwise.
6. **Baselines:** trivial, heuristic, current system.
7. **Model by data type** (`ai-09` table): gradient boosting for tables; fine-tuned pretrained models for images, text and audio; seasonal naive then lag features for time series; retrieve-then-rank for recommendations.
8. **Train and track:** fixed seeds; data hash, code commit, params, metrics per run; tune on validation only. Neural nets: follow the training recipe and the symptom table in `ai-09`.
9. **Threshold by cost**, calibration if people act on probabilities, results per segment.
10. **Serve** batch first; one pipeline for training and serving; log serving features; a fallback; shadow → canary → A/B (`ship`).
11. **Monitor** inputs (PSI), predictions and outcomes; retraining rule.

## Rules
- Never tune on the test set; run it once, with the person's go-ahead.
- Deep learning on tables only with evidence it beats gradient boosting.

## References
`references/ai-09-machine-learning.md`, `references/ai-05-evals-and-iteration.md`, `references/ai-04-compute.md`, `references/ai-10-playbooks.md`.

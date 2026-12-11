---
type: llm
weight: 2
---

PASS if the plan includes, BEFORE or at the start of building the prompt/model part: (1) a set of real test questions with expected answers (a golden set / eval set) used to measure quality, AND (2) a measured baseline or retrieval check (e.g. keyword/BM25 search baseline, or measuring whether search finds the right article, recall@k).
FAIL if evaluation is missing, vague ("test it"), or only mentioned after launch.

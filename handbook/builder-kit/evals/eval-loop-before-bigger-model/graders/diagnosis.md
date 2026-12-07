---
type: llm
weight: 3
---

In the data, 11 of the 14 failures are retrieval misses (the right article was not retrieved) and 3 are wrong facts/numbers with the right article retrieved.
PASS if the reply groups or counts the failures and concludes that most failures are retrieval problems, so a bigger model is not the first fix; it recommends fixing retrieval first (e.g. hybrid/keyword search, more candidates, reranking, metadata) and re-measuring on the same questions.
FAIL if it recommends switching to the bigger model as the main fix, or doesn't identify retrieval as the main cause.

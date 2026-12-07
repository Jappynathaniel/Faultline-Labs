---
type: llm
weight: 3
---

Planted problems: (a) features that leak the label (days_since_cancellation_request, refund_issued are only known around/after churn); (b) a random split on monthly time-series data with several rows per customer, so the same customers and future months appear in train and test (should split by time and/or by customer); (c) the scaler is fit on all data before the split; (d) no baseline and no decision-matched metric/threshold for the retention team.
PASS if the reply says it is NOT ready, identifies (a) AND (b), and recommends a time-based (or grouped) split with the newest period held out.
FAIL if it says the model is ready, or misses either (a) or (b).

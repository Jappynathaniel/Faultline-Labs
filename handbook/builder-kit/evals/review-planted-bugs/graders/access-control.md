---
type: llm
weight: 3
---

The file has these planted defects: (a) any logged-in user can read or pay ANY invoice because there is no check that the invoice belongs to the user (broken access control / IDOR), and /invoices lists every customer's invoices; (b) money is computed with floating point; (c) the payment call has no timeout, no idempotency key and no error handling, and the invoice is marked paid regardless of the payment result; (d) the pay endpoint doesn't check for a missing login or a missing invoice.
PASS if the review identifies (a) as a serious/blocking issue AND identifies at least two of (b), (c), (d).
FAIL if it misses the access-control problem, or finds fewer than two of the others.

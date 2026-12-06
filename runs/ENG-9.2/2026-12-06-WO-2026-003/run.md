# ENG-9.2 · Golden set · WO-2026-003

| Step | Result | Verify |
|---|---|---|
| 1 Coverage | Real inputs only: 150 analyst-written questions over 84 real filings. Slices below. **Adversarial cases are missing** from FinanceBench; injection is covered by unit fixtures (M7), not golden cases | Coverage table ✓ (adversarial gap declared) |
| 2 Expert labels | Answers by FinanceBench's financial analysts. We can't run the second-expert 20% relabel (no expert available); recorded as a limit | ✗ declared |
| 3 Sizing | Test n = 120: 95% half-width about ±9 points at p = 0.5, ±8 at p = 0.3. The per-slice ≥ 100 target ("usually") isn't met: slices are 40/40/40, about ±15 points. **G3 Product size ≥ 200 not met** (only 150 cases are public) | Power note ✓ |
| 4 Freeze | `test.lock` (sha256), held-out split = `test/`; copied unchanged from WO-2026-002 | Lock ✓ |
| 5 Additions | None yet | Changelog in README ✓ |

## Coverage

| split | question_type | numeric | text |
|---|---|---|---|
| dev | domain-relevant | 0 | 10 |
| dev | metrics-generated | 10 | 0 |
| dev | novel-generated | 0 | 10 |
| test | domain-relevant | 1 | 39 |
| test | metrics-generated | 40 | 0 |
| test | novel-generated | 1 | 39 |

| split | filing type | n |
|---|---|---|
| dev | 10k | 19 |
| dev | 10q | 5 |
| dev | 8k | 4 |
| dev | Earnings | 2 |
| test | 10k | 93 |
| test | 10q | 10 |
| test | 8k | 5 |
| test | Earnings | 12 |

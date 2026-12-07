# Outcome: 7B candidate against the DEC-006 criterion

The criterion was set before this run (DEC-006): the candidate replaces the pinned 4B only if it gets more numeric dev cases right than the 4B, without raising confident-wrong.

| Dev, n = 30 (numeric n = 10) | B1 naive (4B) | v3 (4B) | v4 (4B) | **7B candidate** |
|---|---|---|---|---|
| Numeric correct | 3 | 7 | 4 | **2** |
| Numeric wrong without a flag | 7 | 1 | 0 | **1** |
| Abstained (of 30) | 0 | 14 | 14 | **17** |
| Text answered, waiting for human grades | 20 | 8 | 12 | 10 |
| M3 recall@5 | 0.40 | 0.87 | 0.87 | 0.87 |
| M4 traceability | — | 1.00 | 1.00 | 1.00 |
| M5 p95 latency | 77 s | 226 s | 244 s | **253 s** |

**Result: the criterion is not met.** The 7B has fewer numeric cases right than either 4B run, the same or more confident-wrong, more abstentions and higher latency.
- The pin in `config/filings.toml` stays on the 4B. No swap was made, so rule 4 isn't triggered.
- n = 10 numeric cases is small, but the direction is the opposite of the one required, so more cases would not change the decision.

**What this means for the bottleneck:** on this hardware, a model one size larger doesn't fix extraction. The next lever is the v3/v4 choice, which the 40 human text grades decide.

The 7B text answers are not on the grading sheet. They don't affect the decision, and they aren't graded, to save the accountable person time.

# G4 independent challenge (DEC-007 §5)
Reviewer: a separate agent with no build context, running a different model from the builder. It worked read-only.

**Verdict: kill UPHELD WITH CAVEATS.**

## Recomputation
M1 and M2 recomputed from cases.jsonl. All match.

| Run | M1 (correct) | M2 (confident-wrong) |
|---|---|---|
| B1 | 12/30 | 18/30 |
| v3 | 10/30 | 6/30 |
| v4 | 9/30 | 7/30 |

## Grades
All 40 text rows were checked against the blind sheet. None is clearly wrong.

Borderline:
- **Lenient to B1:**
  - items 11 and 60: a bare "Yes";
  - item 13: partial on Boeing's 777X;
  - item 46: "not mentioned" against a gold of "none".
- **Lenient to v3:** items 6 and 52.
- **Possibly harsh to v4:** item 51.

## Fragility
- **B1 leads v3 by 2 cases.** If the 4 lenient B1 credits were removed, B1 would score 8 against v3's 10, and the kill would flip.
- If only items 11 and 60 were removed, the two would tie, and a tie still kills.

**Grades are not changed after the fact.** DEC-007 forbids the builder from changing grades, and the reviewer's flags are judgement calls, not errors.

## Bias the reviewer noted
- **The full system's score is optimistic.** It was tuned over dev (v2 to v4) and still loses.
- **B1's M2 is inflated.** B1 has no abstention path, so its "passages do not contain…" answers count as confident-wrong (items 15, 32, 39, 50, 53).
- **M1 counts an abstention as wrong.** The design trades text coverage for numeric accuracy: 7/10 numeric correct against 3/10 for B1.

## What the result supports
- **Supported:**
  - on dev (n = 30), the system is not shown to beat B1 on M1. The intervals are v3 [0.19, 0.51] and B1 [0.25, 0.58];
  - its confident-wrong rate is much lower.
- **Not supported:** "the components add nothing".

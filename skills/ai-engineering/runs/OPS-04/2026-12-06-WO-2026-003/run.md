# OPS-04 · Frame and specify · WO-2026-003
| # | Step | Evidence | Verify |
|---|---|---|---|
| 1 | Framing page | `framing.md` | Two-sentence restatement written ✓ (a second reader would be better) |
| 2 | Assumption map | `assumptions.md` | 3 riskiest testable (A3, A4, A6) have dev tests ✓; A1 (demand) untestable here |
| 3 | Metrics | WO headings 5, 6 | Every threshold is a number ✓ |
| 4 | Non-AI baseline | `runs/WO-2026-003/2026-12-06-retrieval-dev-bm25-w100000-B0-nonAI/` | Recall@5 0.40 on dev; M1 = 0 by construction ✓ |
| 5 | Spec | WO headings 7–9; cards CMP-006 to CMP-009 | Every invariant has a failing check (verifier fixtures planned) ✓ |
| 6 | Freeze | `work/WO-2026-003.freeze` (approved by the accountable person 2026-12-06) | ✓ G2 |

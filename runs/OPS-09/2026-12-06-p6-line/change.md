# OPS-09 change item · add product line P6 and fix the flow label
Evidence: DEC-005; finding #1 (`runs/WO-2026-003/system-findings.md`).

Proposed diff (not merged; step 4 needs a 24-hour wait or a second reader):
- `sop.md` C.1: rename the column "Product flow (Gremlin)" to "Product flow (firm-owned)". Gremlin is the brand of P1 to P5, not the name of the flow.
- `sop.md` C.2: add the row **P6 · Filing analyst**: cited, code-calculated Q&A over company filings for credit analysts. SOPs that build it: ENG-4.1, ENG-4.2, ENG-9.2, ENG-9.3. Risk: limited (companies, not people); escalates to high-risk if it is ever used to score individuals' creditworthiness (EU AI Act Annex III 5(b)). Demand claim: credit teams would pay to cut the time spent spreading and checking figures from filings.
- `sop.md` C.3: add the row P6: seat subscription / set-up over a lender's memo templates.
- `scripts/check_policy.py` `FLOWS`: accept "Product (firm-owned)" as well, keeping "Product (Gremlin)" for old work orders.
- Glossary: no new terms.

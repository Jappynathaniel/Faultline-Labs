# G1 failure · cause analysis (asked for by the accountable person, 2026-12-06)

## Symptom
G1 isn't passed: 0 of 5 interviews, 0 of 3 unprompted pain descriptions, no workaround observed. The artifacts (234) pass.

## Five whys
1. **Why 0 interviews?** Nobody in the firm has access to credit analysts. Claude can't hold interviews, and the session has no channel to users.
2. **Why did the work start without access?** It came in as a founder directive with a solution attached ("build a RAG for a bank"), not as a customer signal. Intake scored demand 1 and fit 2. Normal Friday triage would have **parked** it.
3. **Why was it promoted anyway?** The handbook has no path for an out-of-strategy, founder-directed item (finding #5). Test-run mode (DEC-002) let WO-2026-001 skip checkpoint 1, and the precedent carried over.
4. **Why does the firm lack access?** Its go-to-market is built around hiring buyers (P1–P5). There's no banking pipeline (`sales/pipeline.csv` has no bank accounts) and no banking advisor.
5. **Root cause:** the firm has no discovery channel into its new target market. **G1 is working correctly.** It caught a missing market connection, not a broken process.

## Indirect evidence found (grade 2: vendor and consultancy sources, not interviews)
| Claim | Source | Supports |
|---|---|---|
| A bank cut credit report production from 20 h to 4 h; spreading "could require a day's work" | Moody's, *Unlocking capacity for growth* | A1 pain (vendor-reported) |
| 40% of bankers say underwriting a loan takes 9–24 h; only 7% automate the credit memo | Abrigo banker survey | pain, low automation |
| Credit-memo drafting is among the most-piloted gen-AI uses across 44 institutions; full deployment is rare | McKinsey, *Banking on gen AI in the credit business* | demand exists, still unsolved |
| Up to 50% analyst time saved on complex memos (proofs of concept) | S&P Global Market Intelligence, Jul 2025 | value claim (vendor) |
| One client: 48 h per financial spread, cut to under 6 h | Decimal Point Analytics | pain (single case) |
| Moody's, S&P (Credit Memo Builder), nCino and others already sell this | same | **competition**: we need a wedge |

**What this changes:**
- Pain and spend are now plausible (evidence 1 → 2).
- Two new facts follow:
  - **Incumbents exist.** Our only defensible wedge is what they don't advertise: every figure traceable to a page with code-checked arithmetic, open models that run on-prem (no data leaves the bank, which matters for RBI and DPDP), and published eval numbers.
  - The buyer is the head of credit or credit risk, not the analyst.

## What would pass G1
- 5 conversations with credit analysts or credit managers about the last borrower they reviewed (script below), drawn from the accountable person's network or LinkedIn.
- 3 of the 5 describe the figure-finding or checking pain without being prompted.
- 1 workaround observed (a screen-share of the spreadsheet).

## Interview script (past behaviour, not opinions)
1. Walk me through the last borrower review you finished. Which documents did you open?
2. Which figures did you have to find yourself? How long did that take?
3. When did a figure or ratio last turn out to be wrong? Who caught it, and what did it cost?
4. What do you use today: spreading tool, terminal, outsourced team? Who pays, and how much?
5. Show me the spreadsheet or memo section you build (screen-share, no client data kept).

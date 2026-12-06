---
description: OPS-14/OPS-11/OPS-15 · Draft a product proposal or a client pilot pack
argument-hint: <account or client> <product | pilot>
---
Draft the commercial pack for: $ARGUMENTS. Use `handbook/sop.md`.

**Product deal (OPS-14 step 6):**
1. Confirm the deal is at Qualified in `sales/pipeline.csv` with a score of 7 or more. If not, stop.
2. Draft a one-page proposal in `sales/proposals/<account>-<date>.md`: their problem in their own words (from the interview log), the success metric, the price from `finance/price-list.md`, start date, and a 14-day expiry. If there is no price list yet, stop and say OPS-15 must run first.

**Client pilot (OPS-11):**
1. Copy `templates/client/` to `clients/<client>/`.
2. Fill the qualification note and the go/no-go screen from evidence. Any "no" or missing item: stop and report it.
3. Draft the scope, the acceptance tests and the SOW. Price it from the cost model with OPS-15; show the margin and flag it if it is under the floor in DEC-pricing.
4. Draft the DPA checklist and the data map (OPS-12). No client data is touched before both are signed.

**Always:** never invent client quotes, numbers or commitments; mark gaps as TODO. Never send anything, and never offer a discount. Pricing, discounts and signatures are the accountable person's decision. End with the list of decisions needed and stop.

# TC-ITM-003 — Changing the price of an item with stock does not change warehouse data
- **Story/AC**: US-15 AC-15-02
- **Type**: Positive (regression)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run after CP3 — ST-28)

## Preconditions
The dataset chain has reached CP3; ITM-S Warehouse Stock = 25, Stock History 6 rows.
## Test data
ITM-S: selling price 2.00 → **2.20**.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Capture Warehouse Stock, batches, Stock History of ITM-S | Stock 25; Sn-a Rem 0 (or hidden), Sn-b 25; 6 rows |
| 2 | Edit ITM-S, change price to 2.20, Save | Saved successfully; the list shows 2.20 |
| 3 | Check Warehouse Stock, batches, Stock History again | Identical to step 1: 25 / Sn-b 25 / 6 rows with the same Quantity |
| 4 | Open receipt IN-02 (`QA-AUTO-INV-L001`) | Unit Price of the ITM-S line is still **1.10** (the purchase price is not changed by the selling price) |
| 5 | Change the price back to 2.00 | Saved successfully |

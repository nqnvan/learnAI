# TC-STK-002 — Checkpoint 1: stock, batches, ledger after 5 Stock In receipts
- **Story/AC**: US-10 AC-10-01, AC-10-03; US-03 AC-03-13; US-11 AC-11-02
- **Type**: Positive (reconciliation)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: CP1 (after ST-05)

## Preconditions
IN-01..IN-05 have been created.
## Test data
DS section 5.2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | ITM-C | Stock **342** = C1 **246** (2027-06-30) + C2 **96** (2026-12-13) |
| 2 | ITM-A | Stock **84** = A1 **60** + A2 **24** (both 2027-05-31) |
| 3 | ITM-S | Stock **162** = Sn-a **102** (2026-12-04) + Sn-b **60** (2027-01-31) |
| 4 | Stock History of ITM-C / ITM-A / ITM-S | **2** rows per item; Σ = 342 / 84 / 162 |
| 5 | Screenshot all 3 Stock History views | Keep as evidence |

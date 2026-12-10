# TC-SOUT-027 — Stock changes midway: Submit/Approve when there is no longer enough stock
- **Story/AC**: US-08 AC-08-13; US-09 AC-09-08
- **Type**: Negative (concurrency)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X avail T ≥ 2 (after IN-X), no Pending receipt contains ITM-X.
## Test data
Two Withdraw receipts, demo01, ITM-X each with Required = T (take everything). Desc `QA-AUTO-contention A`, `QA-AUTO-contention B`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Tab A and tab B both open Stock Out Add, both add ITM-X Required T (not yet Submitted) | Both see avail T |
| 2 | Submit tab A | Pending |
| 3 | Submit tab B (not reloaded) | [A-16, A-30] Server rejects because avail is insufficient; receipt B is not created |
| 4 | If B can be created: Approve A | Completed; ITM-X stock = 0 |
| 5 | Approve B | Immediate pass/fail: must fail, B stays Pending, **stock not negative**. Success or negative stock → Critical bug |
| 6 | Cancel every receipt still Pending; if ITM-X stock = 0 → stock in again with Purchase In ITM-X Loose 10, Desc `QA-AUTO-replenish sandbox stock` | ITM-X has stock for later TCs |

## Notes
If B is rejected at step 3: Approve or Cancel A (record the choice), check that the stock is 0 or T accordingly.

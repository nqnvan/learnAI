# TC-SOUT-014 — Stock Out exceeding the item's stock is blocked (O-12)
- **Story/AC**: US-08 AC-08-07
- **Type**: Boundary / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-10b (ITM-C = 282, no Pending receipt)

## Preconditions
ITM-C avail 282 (C1 246, C2 36). Record the number of SO receipts for M2 = N. The Submit part runs on ITM-X (stock T, avail T).
## Test data
ITM-C: 282, 283, 1000. ITM-X: T + 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Withdraw ITM-C, Required 282 (C1 246 + C2 36) | Valid, the Add button is enabled (do not Submit) |
| 2 | Required 283 | Over-stock error shown immediately; Add button disabled |
| 3 | Required 1000; then delete the row and **leave the ITM-C form, do not Submit** (even if Add succeeds — O-12) | Same as step 2 |
| 4 | New receipt: Withdraw, demo01, Desc `QA-AUTO-over stock`, **ITM-X** Required T+1; click Add | Blocked. O-12: if Add succeeds → do step 5 |
| 5 | Submit | Must be blocked with a clear message; no receipt created |
| 6 | If the receipt is created: record its number and batch allocation; **do not Approve** before recording; try Approve | Approve must fail, the receipt stays Pending [A-16]; then Cancel. If Approve succeeds/stock goes negative → Critical bug |
| 7 | Stock of ITM-C, ITM-X | 282 and T; number of SO receipts = N |

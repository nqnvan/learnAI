# TC-SOUT-007 — A Pending receipt reserves stock: avail of the next receipt is reduced (OUT-02)
- **Story/AC**: US-08 AC-08-10; US-07 AC-07-08
- **Type**: Boundary / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-08, ST-09

## Preconditions
ITM-C 282 (C1 246, C2 36); no Pending receipt contains ITM-C.
## Test data
OUT-02: Withdraw, demo01, ITM-C 40 from C1, Desc `QA-AUTO-Stock Out receipt created with wrong quantity`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create OUT-02, Submit | Pending |
| 2 | Item Management ITM-C | Stock **282**, C1 246 |
| 3 | Open a new Stock Out Add, M2, Add Item ITM-C, Batch Selection | [A-16, Pending Q-16] C1 avail **206**, C2 **36**, total **242** |
| 4 | Required 207 from C1 (or total 243), click Add — **do not click Submit** even if Add succeeds | [A-16] Blocked. If Add succeeds → record (related to O-12), delete the row, leave the form |
| 5 | If avail is still 246/282 (no reservation) | Record; **do not Submit** the receipt on this form. Risk of 2 Pending receipts taking the same goods → see Q-16 |
| 6 | Leave the form | No new receipt |

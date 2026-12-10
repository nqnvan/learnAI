# TC-SOUT-019 — Cannot approve twice: double-click / two tabs (OUT-08)
- **Story/AC**: US-09 AC-09-09
- **Type**: Negative (idempotency)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-25, ST-26

## Preconditions
ITM-S 32 (Sn-a 2, Sn-b 30).
## Test data
OUT-08: Withdraw, demo01, ITM-S 5 from Sn-b, Desc `QA-AUTO-Receipt for testing double Approve click`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create OUT-08 | Pending |
| 2 | Open the Stock Out list in 2 tabs | Both show Pending |
| 3 | Tab 1: Approve, double-click the confirm button | Succeeds exactly once |
| 4 | Tab 2 (not reloaded): Approve | Status error or nothing happens; no 500 error |
| 5 | Tab 2: click Cancel if the button is still there | Rejected; the receipt stays Completed |
| 6 | Item Management, Stock History ITM-S | **27** (Sn-b **25**), exactly **1** Withdraw 5 row |

# TC-SOUT-017 — Withdraw exactly the full Remaining of a batch (OUT-06)
- **Story/AC**: US-08 AC-08-08, AC-08-14; US-10 AC-10-06
- **Type**: Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-21, ST-22

## Preconditions
ITM-A 84 (A1 60, A2 24).
## Test data
OUT-06: Withdraw, demo01, ITM-A 60 from A1, Desc `QA-AUTO-Restock machine VM-C`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Allocate A1 = 60, Add, Submit | Accepted (boundary = avail); Pending |
| 2 | Approve | Completed |
| 3 | Item Management ITM-A | **24**: A1 Rem **0** (hidden or shown as 0 — record), A2 **24**; no negative numbers |
| 4 | Stock Out Add (do not Submit), Batch Selection ITM-A | Only A2 avail **24** (A1 cannot be selected) |
| 5 | Stock History ITM-A | Withdraw **60** (negative) |

# TC-PERM-004 — No permission to approve RET / Stock Out receipts
- **Story/AC**: US-06 AC-06-08; US-09 AC-09-12; US-13 AC-13-07
- **Type**: Security / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06, Q-21)**

## Preconditions
`QA-AUTO-` user lacking Manage Van Return Receipts and Approve Sell-Out Receipts; there is 1 RET and 1 SO in Pending.
## Test data
Pending RET/SO on a sandbox item.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | View the Pending receipt | No Approve/Cancel button (Cancel permission: Pending Q-21) |
| 2 | Call the approve API | Rejected; stock unchanged |

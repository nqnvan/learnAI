# TC-PERM-005 — Creator approves their own receipt (record behaviour)
- **Story/AC**: US-13 AC-13-08; US-09 AC-09-13
- **Type**: Security (segregation of duties)
- **Priority**: P2
- **Automation candidate**: No (Pending Q-23)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — observe during ST-07 and ST-14; Pending Q-23

## Preconditions
The same admin account creates and approves.
## Test data
OUT-01, RT-01.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | While running ST-07, ST-14: is there an Approve button for a receipt you created yourself? | Pending Q-23 (record) |
| 2 | After Approve: do the receipt detail / Stock History store the approver and the time | [A-15] Yes; if not → record an audit gap |

# TC-PERM-006 — Revoking a permission while the user is logged in
- **Story/AC**: US-13 AC-13-09
- **Type**: Security
- **Priority**: P2
- **Automation candidate**: No
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06, Q-21)**

## Preconditions
A logged-in `QA-AUTO-` user has the Create Sell-In Receipt permission.
## Test data
Stock In receipt, sandbox item Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open the form; admin revokes the permission in another tab | — |
| 2 | Submit | Pending Q-21 (proposal: the server rejects) |

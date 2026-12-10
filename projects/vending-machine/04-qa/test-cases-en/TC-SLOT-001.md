# TC-SLOT-001 — Withdraw Approve does not automatically change machine slots (view only)
- **Story/AC**: US-16 AC-16-02
- **Type**: Positive (regression)
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — read-only, **no Save, no Reset** (N/A if M2 has no machine) · Chain: before ST-06 and after ST-07

## Preconditions
M2 has at least 1 machine.
## Test data
OUT-01.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Before ST-07: Setting Slots of 1 M2 machine, screenshot Capacity, Sold Quantity, Stock Sync Status | — |
| 2 | After ST-07: open it again | [A-19, Pending Q-19] Unchanged (except for sales transactions that occur — reconcile with Analytic Transactions) |

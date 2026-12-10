# TC-SLOT-003 — Smoke Analytic Transactions, Machine list, Machine Models, Validator Program
- **Story/AC**: US-16 AC-16-05, AC-16-07, AC-16-08, AC-16-09; US-15 AC-15-11
- **Type**: UI (smoke)
- **Priority**: P3
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — read-only

## Preconditions
Admin.
## Test data
M2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | `/CMS/analytic/transaction`, filter by an M2 item | Loads, no errors |
| 2 | `/CMS/machine/list`, `/CMS/machine/model/list` | Loads; slot stock status is displayed, Total Slot is displayed |
| 3 | Validator Program: open item selection (do not save) | Item list loads |
| 4 | Record whether there is any inventory / inventory-limit-reached warning | Out of scope (A-29), record only |

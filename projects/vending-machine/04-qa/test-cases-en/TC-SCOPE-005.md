# TC-SCOPE-005 — Group containing an inventory-enabled merchant: view and data-creation scope
- **Story/AC**: US-14 AC-14-02, AC-14-04, AC-14-05, AC-14-06, AC-14-07
- **Type**: Security
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06, Q-08)** — no group account linked to an inventory-enabled merchant yet; creating/editing Users not yet permitted

## Preconditions
Group account G containing M2 (needs to be provided).
## Test data
M2 (in G), a merchant outside G.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open the inventory screens, dropdowns, filters | Pending Q-22 (proposal: only merchants belonging to G) |
| 2 | Open the receipt detail / Stock History URL of a merchant outside G | Pending Q-22 (proposal: 403/404) |
| 3 | Create a receipt/supplier/type for a merchant outside G | Pending Q-22 (proposal: rejected) |
| 4 | Supplier, type: per merchant or shared across the group | Pending Q-22/Q-26 |

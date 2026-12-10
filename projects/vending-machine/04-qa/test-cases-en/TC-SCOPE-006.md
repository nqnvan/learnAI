# TC-SCOPE-006 — merchant-demo-2 account: sees only its own data
- **Story/AC**: US-14 AC-14-03, AC-14-05, AC-14-06; US-05 AC-05-11; US-11 AC-11-11
- **Type**: Security
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06, Q-08)** — no merchant-demo-2 login credentials yet

## Preconditions
M2 merchant account (needs to be provided).
## Test data
DS data of M1, M2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In/Out, Suppliers, Item Management | Pending Q-22 (proposal: only M2; M1 receipts/suppliers not visible) |
| 2 | Merchant/Group filters | Pending Q-22 (proposal: locked/hidden) |
| 3 | Receipt detail / Stock History URL of M1 | Pending Q-22 (proposal: denied, no data exposed) |

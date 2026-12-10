# TC-TYP-001 — System type list is correct for each direction IN/OUT
- **Story/AC**: US-04 AC-04-01; US-02 AC-02-04; US-07 AC-07-03
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Logged in as admin.
## Test data
Merchant M2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In Add, select M2, open Type | Contains `Purchase In`, `Operator Return`, M2's custom IN types (e.g. `demo stock in type`, `custom type stock in 3`), `+ Create new type…`; does **not** contain `Withdraw`, `Write Off` |
| 2 | Stock Out Add, select M2, open Type | Contains `Withdraw`, `Write Off`, M2's custom OUT types, `+ Create new type…`; does **not** contain `Purchase In`, `Operator Return` |
| 3 | Change Merchant to M1 in Stock In, open Type | Contains the 2 system types; does **not** contain M2's own custom types |

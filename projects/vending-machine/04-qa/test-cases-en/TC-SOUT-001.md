# TC-SOUT-001 — Stock Out Add form: fields, Merchant, Type
- **Story/AC**: US-07 AC-07-01, AC-07-02, AC-07-03
- **Type**: UI / Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Admin.
## Test data
M2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | `/CMS/inventory/sellout/add` | There are `Merchant *`, Type `*`, Operator `*`, date, Description, item table, Add Item, Submit (record whether there is a Time field) |
| 2 | Open Merchant | Only merchants with Inventory Support enabled (including M1, M2); no merchant that has it disabled |
| 3 | Select M2, open Type | `Withdraw`, `Write Off`, custom OUT types, `+ Create new type…`; no `Purchase In`/`Operator Return` |

# TC-MER-002 — Enabling Inventory Support and the default value on Add Merchant
- **Story/AC**: US-12 AC-12-02, AC-12-03
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06)**

## Preconditions
Permission to create a `QA-AUTO` merchant and turn the flag on.
## Test data
New merchant `QA-AUTO Merchant kho`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add Merchant, observe Inventory Support | [A-17] Off by default |
| 2 | Save; open the Stock In lookup | This merchant is not there |
| 3 | Turn the flag on, save; open the Stock In/Out lookup, Item Management | The merchant is there; items show Warehouse Stock 0 |

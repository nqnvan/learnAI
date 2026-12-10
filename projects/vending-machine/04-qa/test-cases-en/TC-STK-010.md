# TC-STK-010 — Merchant Group column and Warehouse Stock of merchants without warehouse enabled (O-10, O-22)
- **Story/AC**: US-10 AC-10-10, AC-10-07; US-14 AC-14-08
- **Type**: UI
- **Priority**: P2
- **Automation candidate**: No (data comparison)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — read-only

## Preconditions
Admin.
## Test data
M1, M2; one merchant with Inventory Support off that has items.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Merchant List: record the group of M1, M2 and 3 other merchants showing "Group A1 - edit" | — |
| 2 | Item Management: compare the Merchant Group column | Matches the configuration; merchants without a group show `-` |
| 3 | Filter items of a merchant with warehouse off | [A-17, pending Q-17] Warehouse Stock `-`/hidden, no Stock History button (O-22: currently still displayed) |

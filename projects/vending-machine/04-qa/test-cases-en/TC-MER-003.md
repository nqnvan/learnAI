# TC-MER-003 — Turning Inventory Support off while Pending receipts / stock remain; turning it back on
- **Story/AC**: US-12 AC-12-05, AC-12-06, AC-12-07, AC-12-08
- **Type**: Negative / Positive
- **Priority**: P1
- **Automation candidate**: No (configuration operations)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06)**

## Preconditions
A test merchant that is allowed to be turned off/on, with an item with stock 10 and 1 Pending SO receipt.
## Test data
Stock 10; Pending SO 2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Turn the flag off while Pending receipts exist | [A-17] Blocked "Merchant has pending stock receipts" |
| 2 | Cancel the SO, turn the flag off | Confirmation box states total stock 10; Cancel → flag unchanged; Confirm → off |
| 3 | Stock In/Out filtered by the merchant; create a new receipt | Old receipts are read-only or hidden (record which); new ones cannot be created |
| 4 | Turn it back on | Stock 10, batches, Stock History intact, not duplicated |

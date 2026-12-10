# TC-ITM-005 — Deleting an item with 0 stock: while a Pending receipt exists and when only history remains
- **Story/AC**: US-15 AC-15-05, AC-15-06
- **Type**: Negative / Positive
- **Priority**: P2
- **Automation candidate**: No (depends on a rule pending Q-18)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-D (DS 1.2) has been created with stock 0.
## Test data
RET receipt M2, Date today, Desc `QA-AUTO-Pending holding delete-test item`, ITM-D Loose 3.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create the RET above (Pending), record the receipt number | Pending; Warehouse Stock of ITM-D = 0 [A-16] |
| 2 | Delete ITM-D, confirm | [A-18, pending Q-18] Blocked because of a Pending receipt. If it can be deleted: try to Approve the receipt and record the result (must not return a 500 error, must not create "orphan" stock); stop the TC |
| 3 | Cancel the RET receipt | Cancelled; stock 0 |
| 4 | Delete ITM-D again | Can be deleted (or soft-deleted) |
| 5 | Search `QA-AUTO Item xóa thử` in Item Management and Add Item (M2) | No longer present |
| 6 | Open the Stock In list, find the receipt number from step 1 | The Cancelled receipt still shows the item name [A-18] |

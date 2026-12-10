# TC-SOUT-025 — Item with no stock yet: avail 0, cannot be added; then stock in sandbox stock
- **Story/AC**: US-08 AC-08-14
- **Type**: Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-00b (right after TC-ITM-001)

## Preconditions
ITM-X stock 0, no receipts yet.
## Test data
IN-X (DS section 2).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock Out Add, M2, Withdraw, Add Item, search for ITM-X | avail **0** (or the item cannot be selected); no batch |
| 2 | Required 1, Add | Cannot be added |
| 3 | Leave the form; create IN-X (Purchase In, ITM-X Loose 10, Exp 2027-12-31) | Completed; Warehouse Stock ITM-X = **10** |

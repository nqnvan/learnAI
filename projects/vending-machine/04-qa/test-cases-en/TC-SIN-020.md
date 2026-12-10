# TC-SIN-020 — Edit/delete lines before Submit; change Merchant after items have been added
- **Story/AC**: US-03 AC-03-12; US-02 AC-02-14
- **Type**: Positive / UI
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
New Stock In form. **Do not Submit.**
## Test data
M2, Purchase In, Supplier `coca cola`; ITM-X Carton 1, UPC 10, Loose 0.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add a line | Total 10 |
| 2 | Edit the line (if the UI allows): Loose 5 | Total 15 |
| 3 | Delete the line | Table is empty |
| 4 | Add it again, change Merchant to M1 | [A-28] Confirmation dialog; confirm → Type, Supplier, item table are cleared. Under no circumstances keep ITM-X (M2) under M1 |
| 5 | Leave the page | No new receipt |

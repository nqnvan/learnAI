# TC-SUP-006 — Update Supplier: Merchant locked, edit Code/Name, turn Active on/off
- **Story/AC**: US-01 AC-01-07, AC-01-08; US-02 AC-02-15
- **Type**: Positive / Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready (run after TC-ITM-001 because ITM-X is needed)

## Preconditions
ITM-X exists on M2.
## Test data
SUP-T: Code `QA-AUTO-SUP-TMP01`, Name `QA-AUTO Supplier tạm`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add SUP-T (M2) | Status Active |
| 2 | Create Purchase In M2, Supplier SUP-T, Desc `QA-AUTO-Receipt keeping supplier name`, ITM-X Loose 1; Submit | Completed; Warehouse Stock of ITM-X increases by exactly +1 |
| 3 | Edit SUP-T | Update dialog: Merchant locked (cannot be changed), Code `*`, Name `*`, Active toggle; no delete button |
| 4 | Clear Name then save | Not saved, required-field error |
| 5 | Change Name = `QA-AUTO Supplier tạm (đổi tên)`, save | The list shows the new name; the receipt from step 2 and Stock History of ITM-X show the current name (record if they keep the old name) |
| 6 | Turn Active off, save | Status Inactive |
| 7 | Stock In Add (M2), open Supplier | SUP-T is no longer there [proposed, pending Q-26] |
| 8 | Stock In list: open the Supplier filter; view the receipt from step 2 | The old receipt still shows the supplier name; record whether the filter can select an Inactive supplier (proposed: yes) |
| 9 | Turn Active back on | The supplier appears in the dropdown again |

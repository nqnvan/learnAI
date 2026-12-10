# TC-ITM-002 — Editing an item without a description must not display "undefined" (O-11)
- **Story/AC**: US-15 AC-15-03
- **Type**: Negative / UI
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Logged in as admin.
## Test data
New item on M2: Name `QA-AUTO Item không mô tả`, SKU `899QA00000066`, price 1.00, Description **left empty** (a deliberate exception to the Description convention).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create the item above, Description empty | Saved successfully |
| 2 | Click Edit on the item just created | The Description box is **empty**; does not contain the text `undefined` or `null` |
| 3 | Change nothing, click Save | Saved successfully |
| 4 | Open Edit again | Description is still empty; does not become `undefined` |
| 5 | Change Description = `QA-AUTO-description added`, Save, reopen | The entered string is kept exactly |

## Notes
If step 2 shows `undefined` → bug reproducing O-11; step 4 tells whether the string gets saved to the DB. Operate only on the QA-AUTO item.

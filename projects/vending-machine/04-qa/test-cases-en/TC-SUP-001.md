# TC-SUP-001 — Create a new valid supplier on merchant-demo-2
- **Story/AC**: US-01 AC-01-03, AC-01-01
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes (stable CRUD)
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-00a

## Preconditions
Logged in as admin. No supplier with Code `QA-AUTO-SUP-LC01` exists on merchant-demo-2 yet.
## Test data
SUP-N (DS section 1.3): Merchant `merchant-demo-2`; Supplier Code `QA-AUTO-SUP-LC01`; Supplier Name `QA-AUTO Phân phối Lion City`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open `/CMS/inventory/suppliers` | The list has columns Code, Name, Merchant, Merchant Group, Status, Edit; record the total number of rows N (at exploration time: 5) |
| 2 | Click Add Supplier | The dialog has exactly 3 fields: Merchant, Supplier Code `*`, Supplier Name `*` (record if different) |
| 3 | Select Merchant, enter Code and Name, save | Dialog closes, success message shown, no errors |
| 4 | Filter Merchant = `merchant-demo-2` | There is a row with Code `QA-AUTO-SUP-LC01`, Name exactly as entered (Vietnamese diacritics kept), Merchant `merchant-demo-2`, Status Active; total of the whole list = N + 1 |
| 5 | Open Stock In → Add, select Merchant `merchant-demo-2`, open the Supplier dropdown (do not Submit) | Contains None, `coca cola`, `pepsi`, `QA-AUTO Phân phối Lion City` |
| 6 | Change Merchant to `merchant-demo-1`, open Supplier | No SUP-N (SUP-N1 not created yet) and no `coca cola`/`pepsi` from M2 |

## Notes
Contact/address information does not exist on the UI (O-23) — not checked. DS = `04-qa/test-data/realistic-dataset.md`.

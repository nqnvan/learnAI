# TC-MER-001 — Inventory Support column/toggle matches the Stock In/Out lookup (view only)
- **Story/AC**: US-12 AC-12-01, AC-12-04
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready — read-only. **Do not click the toggle**

## Preconditions
Admin.
## Test data
M1, M2, 2 merchants that are currently off.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | `/CMS/merchant/list` | There is an Inventory Support column/toggle; M1, M2 are on |
| 2 | Stock In Add and Stock Out Add, open Merchant | M1, M2 are present; the 2 merchants that are off are not |
| 3 | Compare the number of merchants that are on in the list with the number in the dropdown | Equal |

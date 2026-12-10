# TC-ITM-007 — Regression of filter, search, sort, pagination in Item Management
- **Story/AC**: US-15 AC-15-09
- **Type**: UI (regression)
- **Priority**: P3
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-C, ITM-A, ITM-S, ITM-X have been created.
## Test data
Merchant M2; keyword `QA-AUTO`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Filter Merchant M2, name `QA-AUTO` | Only M2's QA-AUTO items; the total count matches the number of rows |
| 2 | Sort by each column that supports sorting | Correct order; the Warehouse Stock column stays attached to the right item after sorting |
| 3 | Change pages, change rows per page (name filter removed) | No duplicated/missing rows, total unchanged, no errors |

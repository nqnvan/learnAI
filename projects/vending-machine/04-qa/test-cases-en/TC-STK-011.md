# TC-STK-011 — Many batches, Stock History pagination, clicking Receipt #
- **Story/AC**: US-10 AC-10-06, AC-10-08; US-11 AC-11-09, AC-11-10
- **Type**: UI
- **Priority**: P3
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — read-only

## Preconditions
Admin.
## Test data
`coca 1` M2 (9 batches, 23 rows).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | View the Warehouse Stock column | 9 batches (including Rem 0 if shown) do not break the table; total unchanged |
| 2 | Stock History | All 23 rows via pagination/scrolling; no duplicates |
| 3 | Click a Receipt # | Opens the correct receipt if the UI supports it; if it is not clickable → record it |

## Notes
There is no data yet for the case of > 10 batches (AC-10-08).

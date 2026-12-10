# TC-SIN-024 — Displayed time, sort order, pagination keeps filters (O-06)
- **Story/AC**: US-05 AC-05-08, AC-05-12; US-11 AC-11-03
- **Type**: UI
- **Priority**: P3
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready (after CP3)

## Preconditions
The dataset chain is complete.
## Test data
DS section 6.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | For IN-01, IN-04, RT-01: compare Date+Time in the list and in Stock History | [A-25] They match each other and equal the entered values (30/11 08:30; 03/12 14:00; 05/12 16:00) |
| 2 | Filter M2, view the order | Descending by Receipt Date + Time |
| 3 | Filter M2 + Status Completed, go to page 2, change rows per page | Filters are kept; total unchanged |

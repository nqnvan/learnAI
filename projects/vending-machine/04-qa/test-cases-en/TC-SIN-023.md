# TC-SIN-023 — Filter by Receipt Date range (endpoints, From > To)
- **Story/AC**: US-05 AC-05-03
- **Type**: Boundary
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready (after ST-05)

## Preconditions
IN-01..IN-05 have been created with the correct backdated dates.
## Test data
M2, Batch No./Item used to exclude old data: Item ITM-C.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Item ITM-C, From = To = 2026-11-30 | Only IN-01 |
| 2 | From 2026-11-30, To 2026-12-03 | IN-01, IN-04 (both endpoints included) [A-25] |
| 3 | From 2026-12-04, To 2026-12-01 | Date range error/selection not allowed, or empty; no 500 error |

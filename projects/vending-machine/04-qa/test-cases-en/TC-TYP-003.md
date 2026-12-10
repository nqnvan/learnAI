# TC-TYP-003 — Create a custom OUT type with the same name as an IN type (different direction)
- **Story/AC**: US-04 AC-04-02, AC-04-03
- **Type**: Positive / Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-00c

## Preconditions
TC-TYP-002 passed.
## Test data
TY-OUT (DS 1.4).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock Out Add, M2, Type → `+ Create new type…`, enter `QA-AUTO Điều chuyển nội bộ`, save | [A-20, pending Q-20] Created successfully (different direction), pre-selected. If a duplicate is reported: record it and create `QA-AUTO Điều chuyển nội bộ OUT` |
| 2 | Reload, M2, open Type in Stock Out | The new OUT type is there exactly once |
| 3 | Open Type in Stock In M2 | Still only 1 IN type with this name (not duplicated) |
| 4 | Stock Out Add, M1, open Type | This OUT type is not there |

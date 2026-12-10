# TC-TYP-002 — Create a custom IN type directly in the Stock In form
- **Story/AC**: US-04 AC-04-02, AC-04-03
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-00c

## Preconditions
Logged in as admin; M2 does not yet have an IN type `QA-AUTO Điều chuyển nội bộ`.
## Test data
TY-IN (DS 1.4).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In Add, M2, Type → `+ Create new type…`, enter `QA-AUTO Điều chuyển nội bộ`, save | Created successfully and **pre-selected** in the Type field |
| 2 | Reload the page, select M2, open Type | The new type is in the list, exactly once |
| 3 | Select M1, open Type | This type is not there [pending Q-20: per merchant] |
| 4 | Stock Out Add, M2, open Type (before TC-TYP-003) | This type is not there (an IN type does not leak into OUT) |
| 5 | Open the Stock In list, Type filter | Record that the new type is in the filter |

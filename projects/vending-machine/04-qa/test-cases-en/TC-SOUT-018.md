# TC-SOUT-018 — Stock Out with a custom type and Approve (OUT-07)
- **Story/AC**: US-09 AC-09-07; US-04 AC-04-10
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-23, ST-24

## Preconditions
ITM-A 24 (A2 24); TY-OUT already created.
## Test data
OUT-07: TY-OUT, demo01, ITM-A 6 from A2, Desc `QA-AUTO-Transfer to secondary warehouse`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create OUT-07 | **Pending** [A-15]; ITM-A 24 |
| 2 | Approve | Completed |
| 3 | Item Management ITM-A | **18** (A2 18) |
| 4 | Stock History ITM-A | `QA-AUTO Điều chuyển nội bộ` **6** (negative), Collected By demo01 |

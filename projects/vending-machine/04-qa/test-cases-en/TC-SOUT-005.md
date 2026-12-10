# TC-SOUT-005 — Create a Withdraw receipt: Pending, stock not yet deducted (OUT-01)
- **Story/AC**: US-07 AC-07-07, AC-07-08; US-08 AC-08-02; US-10 AC-10-04
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-06 (run TC-SOUT-012, 013 immediately before; TC-SLOT-001 step 1 immediately before)

## Preconditions
CP1: ITM-C = 342 (C1 246, C2 96).
## Test data
DS OUT-01: M2, Withdraw, Operator demo01, Date 2026-12-06, Desc `QA-AUTO-Restock machine VM-A`, ITM-C 60 from C2 (selected manually).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add Item, select ITM-C, open Batch Selection | 2 batches: C1 avail **246** (2027-06-30), C2 avail **96** (2026-12-13); total avail **342** |
| 2 | Required Quantity 60, allocate manually C2 = 60, C1 = 0; Add; Submit | Created successfully |
| 3 | Stock Out list | Receipt `SO-yyyyMMdd-nnnn` [A-13], Status **Pending**, operator demo01, ITM-C 60, has Approve/Cancel |
| 4 | Item Management ITM-C | Stock **342**; C1 246, C2 96 [A-16, Pending Q-16] |
| 5 | Stock History ITM-C | Still 2 rows [A-16, Pending Q-10c] |

## Notes
Record the receipt number in DS section 6.

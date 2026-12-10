# TC-RET-001 — Create an Operator Return receipt: Pending, no effect on stock yet (RT-01, RT-02)
- **Story/AC**: US-06 AC-06-01, AC-06-02
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes (after Q-10 is settled)
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-11, ST-12

## Preconditions
CP after ST-10: ITM-C = 282 (C1 246, C2 36); Stock History of ITM-C has 3 rows (if the ledger does not record Cancelled receipts).
## Test data
DS section 3: RT-01 (R 20, W 5, Exp 2026-12-13, 2026-12-05 16:00), RT-02 (R 10, 16:30).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In Add, M2, Type `Operator Return` | **Record all fields** of the form and the Add Item box (is there Supplier? Operator? Write Off Quantity? source batch?) — screenshot |
| 2 | Enter RT-01, Submit | Number `RET-yyyyMMdd-nnnn`, Status **Pending**, has Approve / Cancel buttons |
| 3 | Item Management ITM-C | Stock **282**, no RET batch [A-16] |
| 4 | Stock History of ITM-C | No new row — pending Q-10c (record the actual row count and content) |
| 5 | Create RT-02, Submit | Pending; RET number differs from RT-01 |
| 6 | Check ITM-C stock again | **282** |

## Notes
If the form has no Write Off: create RT-01 with Loose 20, use the "if W=0" column of DS section 5 from ST-14 on.

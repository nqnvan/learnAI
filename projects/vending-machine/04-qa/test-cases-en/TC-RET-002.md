# TC-RET-002 — Approve a RET receipt with Write Off: stock, batches, ledger (RT-01)
- **Story/AC**: US-06 AC-06-03, AC-06-10; US-11 AC-11-07
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: No (pending Q-10)
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready — **collect data, quantity expectations Pending Q-10** · Chain: ST-14

## Preconditions
RT-01 Pending; RT-02 has been Cancelled; ITM-C = 282; Stock History of ITM-C has been captured.
## Test data
RT-01: R = 20, W = 5.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In list, RT-01, Approve | There is a confirmation box (record its content) |
| 2 | Confirm | Status **Completed**; Approve/Cancel buttons disappear |
| 3 | Item Management ITM-C | Pending Q-10 (proposed: **297** = 282 + 20 − 5). Alternative values to record: 302 (W not deducted), 292, other. If the form has no W: 302 |
| 4 | ITM-C batch list | Pending Q-10 (proposed: new batch numbered as the RET, Rem **15**, Exp 2026-12-13; C1 246, C2 36). Record: whether it adds a new batch or returns to C2; where Exp comes from |
| 5 | Stock History of ITM-C | Pending Q-10 (proposed: Operator Return **+20** and Write Off **−5**, or 1 row +15). Record verbatim Type, Quantity, sign, Receipt #, Performed By, Collected By |
| 6 | Compare Σ ledger with Warehouse Stock and Σ Rem | Mandatory invariant (counts for pass/fail, BR-13): Warehouse Stock = Σ Rem. Σ ledger = Warehouse Stock — concluded after Q-10; if they differ, record a High suspected issue |

## Notes
Carry the figures over to TC-STK-003 and TC-STK-005.

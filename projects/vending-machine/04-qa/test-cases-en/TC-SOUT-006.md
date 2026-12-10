# TC-SOUT-006 — Approve a Withdraw receipt: deduct the correct batch, write the ledger (OUT-01)
- **Story/AC**: US-09 AC-09-04, AC-09-03; US-10 AC-10-04; US-11 AC-11-05
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-07

## Preconditions
OUT-01 Pending; ITM-C 342.
## Test data
OUT-01.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open the OUT-01 detail | ITM-C 60, batch `QA-AUTO-INV-C002`, Operator demo01 |
| 2 | Approve, confirm | Status **Completed**; Approve/Cancel buttons gone |
| 3 | Item Management ITM-C | Stock **282**; C1 **246**, C2 **36** |
| 4 | Stock History ITM-C | 1 new row: Withdraw, **60** (negative sign [A-25]), Receipt # = OUT-01 number, Supplier empty, Collected By **demo01**, Performed By = creating user [A-15] |
| 5 | OUT-01 detail | Record whether the approver/approval time is shown [A-15] |
| 6 | Stock In list, IN-04 | ITM-C Remaining **36** |

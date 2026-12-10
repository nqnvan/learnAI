# TC-SIN-005 — Batch/Invoice No. left empty: the system auto-generates an SI number (IN-03)
- **Story/AC**: US-02 AC-02-06, AC-02-11
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-03

## Preconditions
ITM-A stock 0. Before creating: filter M2 Stock In and look at the largest existing `SI-20261206-*` and `SI-20261201-*` numbers (record them).
## Test data
DS IN-03: 2026-12-01 09:00, Supplier `pepsi`, No. **empty**, Desc `QA-AUTO-Receive 5 cartons of Aquafina`; ITM-A 0.55, Carton 5, UPC 12, Loose 0, Exp 2027-05-31.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add item | Total **60** |
| 2 | Submit | Completed |
| 3 | Read the receipt number in the list | Matches the pattern `^SI-\d{8}-\d{4}$`; `nnnn` = largest M2 number of the same day + 1 (or 0001) [A-13] |
| 4 | Compare `yyyyMMdd` with the creation date (20261206) and Receipt Date (20261201) | [A-13, Pending Q-13] proposal: creation date. Record the actual value |
| 5 | Item Management ITM-A | Stock **60**, batch = the newly generated receipt number, Rem 60, Exp 2027-05-31 |
| 6 | Stock History ITM-A | Purchase In **+60**, Supplier `pepsi` |

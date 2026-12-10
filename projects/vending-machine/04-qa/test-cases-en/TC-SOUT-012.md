# TC-SOUT-012 — Batch suggestion order by FEFO, ties on expiry by FIFO (O-13)
- **Story/AC**: US-08 AC-08-02, AC-08-03
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (after CP1, before ST-06) — **do not Submit**

## Preconditions
CP1.
## Test data
ITM-C: C1 (2027-06-30, stocked in 11-30), C2 (2026-12-13, stocked in 12-03). ITM-A: A1, A2 both 2027-05-31 (stocked in 12-01, 12-04). ITM-S: Sn-a (2026-12-04), Sn-b (2027-01-31).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock Out Add, M2, Withdraw, Batch Selection ITM-C | Lists both C1 246, C2 96. Order: Pending Q-11 (FEFO proposal: **C2 before C1**) |
| 2 | Batch Selection ITM-A | A1 60, A2 24. Order: Pending Q-11 (proposal: A1 before A2) |
| 3 | Type Write Off, Batch Selection ITM-S | Pending Q-11 (proposal: Sn-a before Sn-b) |
| 4 | Record the actual order for the 3 items (screenshots) | No receipt saved |

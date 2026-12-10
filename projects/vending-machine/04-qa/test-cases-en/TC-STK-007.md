# TC-STK-007 — Pending / Cancelled receipts: stock unchanged; whether the ledger records them
- **Story/AC**: US-11 AC-11-06; US-10 AC-10-04; US-06 AC-06-02
- **Type**: Negative (reconciliation)
- **Priority**: P1
- **Automation candidate**: No (pending Q-10)
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready — run interleaved: after ST-08, ST-10, ST-12, ST-13

## Preconditions
The chain up to ST-08.
## Test data
OUT-02, RT-01, RT-02.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | After ST-08 (OUT-02 Pending): Stock + History of ITM-C | Stock **282** [A-16]; is there an OUT-02 row? Pending Q-10c (proposed: no, 3 rows) |
| 2 | After ST-10 (Cancelled) | Stock **282**; pending Q-10c |
| 3 | After ST-12 (RT-01, RT-02 Pending) | Stock **282**; pending Q-10c |
| 4 | After ST-13 (RT-02 Cancelled) | Stock **282**; pending Q-10c |
| 5 | At each milestone record the number of ledger rows and Σ | Data for TC-STK-005 |

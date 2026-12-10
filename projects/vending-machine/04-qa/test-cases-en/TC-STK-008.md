# TC-STK-008 — Re-reconcile the existing data `coca 1` / merchant-demo-2 (O-03)
- **Story/AC**: US-11 AC-11-08; US-06 AC-06-09; US-10 AC-10-02
- **Type**: Positive (reconciliation, read-only)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready — read-only, run at any time

## Preconditions
Do not perform any operation on `coca 1`.
## Test data
`coca 1` M2. Figures at exploration time: Stock 274 (batches 78,102,9,0,59,13,11,1,1); 23 rows; in 371 − out 128 = 243.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Warehouse Stock and batches | Stock = Σ Rem (pass/fail immediately); proposed 274 if nobody has operated on it — if different, record the new figure |
| 2 | Copy the entire Stock History (all pages) into the execution report | 23 rows (or the new number) |
| 3 | Sum by each Type and the signed total | Pending Q-10: Σ ledger = Warehouse Stock. Currently a suspected difference of **31** (243 vs 274) |
| 4 | Look up each Receipt # of the Withdraw/Write Off/RET rows: receipt status | List the rows belonging to Pending/Cancelled receipts; recalculate Σ after excluding them. Record the remaining Δ |
| 5 | Calculate an additional variant excluding the RET's Write Off | Compare with the figure at exploration time (256, still off by 18) |

## Notes
Δ ≠ 0 after Q-10 is settled → High bug.

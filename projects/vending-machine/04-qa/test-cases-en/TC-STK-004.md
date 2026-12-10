# TC-STK-004 — Final reconciliation of items WITHOUT Operator Return (ITM-A, ITM-S)
- **Story/AC**: US-11 AC-11-07, AC-11-02; US-10 AC-10-09
- **Type**: Positive (reconciliation)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: CP3 (after ST-28) — the AC depends on Q-10 in US-11; run per the proposal (ledger records only Completed receipts), "Pending Q-10" for the final verdict

## Preconditions
ST-01..ST-28 done.
## Test data
DS section 5.4.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock History of ITM-A | **4** rows: +60, +24, −60, −6 |
| 2 | Σ ledger / Warehouse Stock / Σ Rem of ITM-A | **18 / 18 / 18** (A1 0, A2 18) |
| 3 | Stock History of ITM-S | **6** rows: +102, +60, −30, −100, −5, −2 |
| 4 | Σ ledger / Warehouse Stock / Σ Rem of ITM-S | **25 / 25 / 25** (Sn-a 0, Sn-b 25) |
| 5 | No rows for Pending/Cancelled receipts | Correct [pending Q-10c] |
| 6 | If Δ ≠ 0 | High bug: attach all ledger rows, batches, receipt numbers (O-03 reproduced in a flow without RET) |

## Notes
Warehouse Stock ≠ Σ Rem is an immediate fail, independent of Q-10.

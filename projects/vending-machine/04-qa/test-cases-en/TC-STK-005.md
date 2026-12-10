# TC-STK-005 — Final reconciliation of ITM-C (with RET + Write Off): confirm/refute O-03 on clean data
- **Story/AC**: US-11 AC-11-07, AC-11-08; US-06 AC-06-03; US-10 AC-10-09
- **Type**: Positive (reconciliation)
- **Priority**: P1
- **Automation candidate**: No (pending Q-10)
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready — collect data, expectations Pending Q-10 · Chain: CP3 (after ST-28)

## Preconditions
TC-STK-004 has been run.
## Test data
DS section 5.4 and the "Phân tích lệch" table.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Copy the entire Stock History of ITM-C | Pending Q-10 (proposed: +246, +96, −60, +20, −5, −6) |
| 2 | Signed Σ ledger | Pending Q-10 (proposed **291**) |
| 3 | Warehouse Stock | Pending Q-10 (proposed **291**; W=0: 296) |
| 4 | Σ batch Rem | Pass/fail immediately: = Warehouse Stock (proposed 240 + 36 + 15; or 240 + 51 if RT-01 is merged into C2 — Pending Q-10b) |
| 5 | Δ = Warehouse Stock − Σ ledger; compare with the analysis table in DS 5.4 | Pending Q-10 (proposed 0). Record the conclusion: O-03 reproduced / not reproduced / form of the discrepancy |
| 6 | Calculate 2 more variants: Σ excluding the Write Off row that accompanies the RET; Σ treating the RET as +(R) | Record all 3 figures for the PM to send to STYL |

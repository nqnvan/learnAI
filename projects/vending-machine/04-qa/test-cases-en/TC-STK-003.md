# TC-STK-003 — Checkpoint 2: reconcile ITM-C right after Approving the RET (before any separate Write Off)
- **Story/AC**: US-11 AC-11-07; US-10 AC-10-09; US-06 AC-06-03
- **Type**: Positive (reconciliation)
- **Priority**: P1
- **Automation candidate**: No (pending Q-10)
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready — collect data, Pending Q-10 · Chain: CP2 (after ST-14)

## Preconditions
ST-01..ST-14 done.
## Test data
DS section 5.3.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Copy the ITM-C batch table | Pending Q-10 (proposed: C1 246, C2 36, R1 15; if RT-01 is merged into C2 with the same expiry date 2026-12-13: C1 246, C2 51). C1 = 246 is pass/fail immediately |
| 2 | Warehouse Stock of ITM-C | Pass/fail immediately: = Σ batch Rem. Value: pending Q-10 (proposed **297**; W=0: 302) |
| 3 | Copy Stock History of ITM-C, add with signs | Pending Q-10 (proposed Σ = 246+96−60+20−5 = **297**) |
| 4 | Δ = Warehouse Stock − Σ ledger | Pending Q-10 (proposed **0**). Record Δ and compare with the analysis table in DS 5.4 |
| 5 | Check for rows of OUT-02 (−40) or RT-02 (+10) | Pending Q-10c (proposed: none) |
| 6 | ITM-A, ITM-S | Unchanged from CP1: 84, 162 (pass/fail immediately) |

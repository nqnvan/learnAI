# TC-SOUT-016 — Withdraw a non-expired batch of an item that has an expired batch (OUT-04)
- **Story/AC**: US-09 AC-09-04; US-08 AC-08-02
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-17, ST-18

## Preconditions
ITM-S 162 (Sn-a 102, Sn-b 60).
## Test data
OUT-04: Withdraw, demo01, ITM-S 30 from Sn-b, Desc `QA-AUTO-Restock machine VM-B`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create OUT-04 | Pending; ITM-S 162 |
| 2 | Approve | Completed |
| 3 | Item Management ITM-S | **132**: Sn-a **102**, Sn-b **30** (the selected batch is deducted correctly even with the same Batch No.) |
| 4 | Stock History ITM-S | Withdraw **30** (negative), Collected By demo01 |

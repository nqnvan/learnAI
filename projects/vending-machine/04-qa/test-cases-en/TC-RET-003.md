# TC-RET-003 — Cancelling a Pending RET receipt does not change stock (RT-02)
- **Story/AC**: US-06 AC-06-04
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-13

## Preconditions
RT-02 Pending; ITM-C = 282.
## Test data
RT-02 (R = 10).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Click Cancel on RT-02, close/do not confirm | Still Pending |
| 2 | Cancel, confirm | Status **Cancelled**; no more Approve/Cancel buttons |
| 3 | Item Management ITM-C | Stock **282**; C1 246, C2 36; no batch from RT-02 |
| 4 | Stock History of ITM-C | No row with a +10 effect — pending Q-10c (if there is a row: record how it is marked) |
| 5 | Filter Status Cancelled, Item ITM-C | RT-02 is shown |

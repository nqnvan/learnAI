# TC-SIN-006 — Receive a 2nd batch of the same item with a nearer expiry date (≤ 7 days) (IN-04)
- **Story/AC**: US-03 AC-03-13, AC-03-10; US-10 AC-10-01, AC-10-03
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-04

## Preconditions
ITM-C stock 246 (ST-01).
## Test data
DS IN-04: 2026-12-03 14:00, `coca cola`, No. `QA-AUTO-INV-C002`, Desc `QA-AUTO-Receive Coca batch 2 near expiry`; ITM-C 0.88, Carton 4, UPC 24, Loose 0, Exp 2026-12-13.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add item | Total **96** |
| 2 | Submit | Completed |
| 3 | Item Management ITM-C | Warehouse Stock **342**; batch C1 `...C001` Rem **246** (2027-06-30), C2 `...C002` Rem **96** (2026-12-13) |
| 4 | Stock History ITM-C | 2 rows: +246, +96; Σ = 342 |

# TC-SOUT-022 — Add the same item twice on one Stock Out receipt
- **Story/AC**: US-08 AC-08-12
- **Type**: Boundary / Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X avail T ≥ 2.
## Test data
Row 1: ITM-X Required T; row 2: ITM-X Required 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add row 1 | OK |
| 2 | Add ITM-X again, Required 1 | [A-27] Merged/duplicate reported/avail = 0; total allocation does not exceed T |
| 3 | If it can be added: Submit (Desc `QA-AUTO-duplicate item`) | Blocked because total T+1 > stock. If it can be created: log a bug, Cancel; stock = T |

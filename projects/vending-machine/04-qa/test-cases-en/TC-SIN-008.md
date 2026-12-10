# TC-SIN-008 — Carton > 0 but Unit Per Carton empty or 0
- **Story/AC**: US-03 AC-03-04
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Stock In Add, M2, Purchase In; ITM-X. Record Warehouse Stock of ITM-X = T.
## Test data
Carton 2, UPC empty / 0, Loose 0 and Loose 5.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Carton 2, UPC empty, Loose 0, Add | [A-27] Error requiring Unit Per Carton; no line added |
| 2 | Carton 2, UPC 0, Loose 5, Add | Error; must not silently calculate Total = 5 and drop the 2 cartons |
| 3 | If any line gets added: record the displayed Total, **do not Submit**, delete the line | Warehouse Stock of ITM-X = T |

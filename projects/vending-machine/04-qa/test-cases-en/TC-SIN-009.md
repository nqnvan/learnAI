# TC-SIN-009 — Total Quantity = 0 cannot be added
- **Story/AC**: US-03 AC-03-05
- **Type**: Boundary / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Stock In Add, M2, Purchase In, Desc `QA-AUTO-total 0`. Record ITM-X stock = T.
## Test data
ITM-X: (Carton 0, UPC 24, Loose 0); (all empty).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Carton 0, UPC 24, Loose 0, Add | Total 0; error/Add button disabled |
| 2 | Leave all 3 fields empty, Add | Same as above |
| 3 | If a 0 line gets added: Submit | Must be blocked. If a receipt gets created → bug; record the receipt number, ITM-X stock still = T |
| 4 | Valid lower boundary: Loose 1, Add (do not Submit) | Total **1**, added successfully |

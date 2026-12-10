# TC-STK-001 — Clean data baseline before the reconciliation chain
- **Story/AC**: US-10 AC-10-01; US-11 AC-11-01
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: end of ST-00 (before ST-01)

## Preconditions
TC-ITM-001 passed.
## Test data
ITM-C, ITM-A, ITM-S.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Item Management M2 | 3 items with Warehouse Stock **0**, no batches |
| 2 | Stock History of each item | 0 rows; all columns Date, Type, Quantity, Receipt #, Supplier, Performed By, Collected By |
| 3 | Stock In and Stock Out, filter Item by each item | 0 receipts |

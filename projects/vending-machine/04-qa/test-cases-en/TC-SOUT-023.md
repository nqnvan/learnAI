# TC-SOUT-023 — Stock Out list: filters, pagination, detail
- **Story/AC**: US-09 AC-09-01, AC-09-02, AC-09-03
- **Type**: Positive / UI
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready (after CP3)

## Preconditions
OUT-01..OUT-09 have been processed.
## Test data
M2; ITM-S, ITM-C.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open Stock Out | Columns date, merchant, type, operator, items, status, action; 10 rows/page (O-18) |
| 2 | Filter M2 + Item ITM-S + Status Completed | **4** receipts: OUT-04, 05, 08, 09 |
| 3 | Item ITM-C + Status Cancelled | Only OUT-02 (+ cancelled receipts from negative TCs if accidentally created) |
| 4 | Item ITM-C + Type Write Off | Only OUT-03 |
| 5 | Non-existent receipt number `SO-00000000-0000` | Empty state |
| 6 | OUT-05 detail | ITM-S, batch `QA-AUTO-INV-L001` Exp 2026-12-04, Qty 100, Operator demo01, Performed By; record the approver/approval time [A-15] |

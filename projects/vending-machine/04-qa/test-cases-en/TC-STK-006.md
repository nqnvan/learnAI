# TC-STK-006 — Stock History: columns, Quantity sign, Date, Supplier, Performed By, Collected By
- **Story/AC**: US-11 AC-11-01, AC-11-03, AC-11-04, AC-11-05
- **Type**: Positive / UI
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (after CP3)

## Preconditions
The chain is complete.
## Test data
ITM-S, ITM-C.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open Stock History of ITM-S | All 7 columns; every row belongs to ITM-S |
| 2 | Quantity | [A-25, pending Q-25] Stock in positive, stock out negative or with a clear indicator. If both are positive numbers with no direction → log a UI bug |
| 3 | Date of the 2 stock-in rows | [A-25] = 2026-11-30 10:00; record if it is the actual creation time |
| 4 | Sorting | [A-25] Date descending |
| 5 | Supplier | Purchase In rows = SUP-N; stock-out rows empty |
| 6 | Collected By | 4 stock-out rows (30, 100, 5, 2) = demo01 [A-25]; stock-in rows empty |
| 7 | Performed By | Every row = the admin user in use [A-15] |
| 8 | ITM-C, IN-01 row | Receipt # `QA-AUTO-INV-C001`, Supplier `coca cola`, no M1 row (+48) |

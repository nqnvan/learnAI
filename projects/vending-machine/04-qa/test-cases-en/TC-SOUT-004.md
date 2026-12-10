# TC-SOUT-004 — Submit a Stock Out receipt with no items
- **Story/AC**: US-07 AC-07-06
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Record the number of SO receipts for M2 = N.
## Test data
M2, Withdraw, Operator demo01, Desc `QA-AUTO-SO no item`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Submit while the item table is empty | Message requiring at least 1 item (`Please add at least 1 item to submit.` [A-27]); not created |
| 2 | Count the SO receipts for M2 | = N |

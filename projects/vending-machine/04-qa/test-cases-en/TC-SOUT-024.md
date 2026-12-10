# TC-SOUT-024 — Future-dated Stock Out receipt; clicking Submit twice
- **Story/AC**: US-07 AC-07-12, AC-07-11
- **Type**: Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X stock T ≥ 3; record the number of SO receipts for M2 = N.
## Test data
Withdraw, demo01, ITM-X 1. Desc `QA-AUTO-future date`, `QA-AUTO-double submit SO`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Date 2026-12-07, Submit | Pending Q-25 (proposal: error). If it can be created: Cancel |
| 2 | Date today, double-click Submit | Exactly **1** new Pending receipt |
| 3 | Cancel the receipt from step 2 | Cancelled; ITM-X = T |

# TC-SOUT-002 — Operator left empty or "— None —" (O-15)
- **Story/AC**: US-07 AC-07-04
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X has stock T ≥ 1 (after IN-X). Record the number of SO receipts for M2 = N.
## Test data
M2, Withdraw, Desc `QA-AUTO-operator none`, ITM-X 1 (batch X1).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Fill in everything, do not select an Operator, Submit | Operator required error; no receipt created |
| 2 | Select `— None —`, Submit | Pending Q-14 (proposal A-14: "Operator is required", not created) |
| 3 | If a receipt could be created: record its number, check the Operator column, then **Cancel** | ITM-X = T; log a suspected O-15 bug |
| 4 | Count the SO receipts for M2 | = N (per the proposal) |

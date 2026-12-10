# TC-SCOPE-001 — Admin sees inventory data of all merchants
- **Story/AC**: US-14 AC-14-01
- **Type**: Positive / Security (data scope)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (after TC-SCOPE-002)

## Preconditions
M1, M2 data has been created.
## Test data
M1, M2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In, no merchant filter, Batch No. `QA-AUTO-INV-C001` | **2** receipts: one M1 (48/40), one M2 (ITM-C) |
| 2 | Stock Out, no filter | Receipts of both M1 and M2 are visible |
| 3 | Suppliers, Name `QA-AUTO Phân phối` | 2 rows (M1, M2) |
| 4 | Merchant / Merchant Group filters | Can list both M1, M2 and their groups |

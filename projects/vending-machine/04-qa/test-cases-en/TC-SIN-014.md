# TC-SIN-014 — Future Receipt Date; Date/Time left empty
- **Story/AC**: US-02 AC-02-13, AC-02-12
- **Type**: Negative / Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Record ITM-X stock = T.
## Test data
Purchase In M2, Desc `QA-AUTO-invalid date`, ITM-X Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Clear Date, Submit | Required-field error; not created |
| 2 | Clear Time, Submit | Required-field error; not created |
| 3 | Date = 2026-12-07, Submit | Pending Q-25 (proposal A-25: future date error). If it gets created: record the receipt number, the generated number and its position in Stock History; ITM-X = T + 1 |
| 4 | Check ITM-X stock | = T (+1 only if step 3 created a receipt) |

# TC-SIN-011 — Expiry Date equal to or before Receipt Date (O-14)
- **Story/AC**: US-03 AC-03-09, AC-03-08, AC-03-10
- **Type**: Boundary / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X; record Warehouse Stock = T.
## Test data
Purchase In M2, Receipt Date 2026-12-06, Desc `QA-AUTO-expiry date check`, Loose 1. Expiry: 2026-12-05 / 2026-12-06 / 2026-12-07 / empty.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Expiry 2026-12-05, Add, Submit | Pending Q-12 (proposal A-12: error "Expiry date must be after receipt date", no receipt created). Record the actual behaviour |
| 2 | Expiry 2026-12-06 (= stock-in date), Add, Submit | Pending Q-12 (proposal: error). O-14 shows it is currently allowed |
| 3 | Expiry 2026-12-07, Submit | Completed receipt created; ITM-X +1, batch Exp 2026-12-07 |
| 4 | Expiry empty, Submit | [A-12] Created successfully; batch Exp shows `-`/empty; ITM-X +1 |
| 5 | Reconcile ITM-X stock | = T + number of receipts successfully created in this TC (+1 per receipt) |

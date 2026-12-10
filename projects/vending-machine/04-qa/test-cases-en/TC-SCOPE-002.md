# TC-SCOPE-002 — Data isolation between merchant-demo-1 and merchant-demo-2; duplicate receipt number across merchants (O-07)
- **Story/AC**: US-02 AC-02-07; US-03 AC-03-01; US-14 AC-14-06; US-11 AC-11-01
- **Type**: Positive / Security (data scope)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-05b, ST-29

## Preconditions
SUP-N1, ITM-C1 have been created; IN-01 (M2) has been created.
## Test data
DS IN-M1, OUT-M1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create IN-M1: No. `QA-AUTO-INV-C001` on M1, ITM-C1 Carton 2, UPC 24, Exp 2027-03-31 | **Success** (duplicate number across merchants [A-13]); ITM-C1 = **48** |
| 2 | ITM-C (M2) | Unchanged from before step 1 (342 if at ST-05b) |
| 3 | Add Item in M1 Stock In, search `QA-AUTO` | Only M1 items; Supplier has SUP-N1, `coca`, `aquafina`; does not have `coca cola`, `pepsi` |
| 4 | M1 Stock In/Out Type | No M2 TY-IN / TY-OUT |
| 5 | OUT-M1: Withdraw 8, Operator OP-M1, Approve | ITM-C1 = **40** |
| 6 | Stock History ITM-C1 | Exactly **2** rows (+48, −8); no M2 rows |
| 7 | Stock History ITM-C (M2) | No +48 / −8 rows |
| 8 | Filter Stock In by Merchant M2 + No. `QA-AUTO-INV-C001` | Only the M2 receipt (ITM-C) |

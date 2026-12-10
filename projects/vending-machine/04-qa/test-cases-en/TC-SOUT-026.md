# TC-SOUT-026 — Change Merchant after adding items; partial-match item search
- **Story/AC**: US-07 AC-07-10; US-08 AC-08-01
- **Type**: UI
- **Priority**: P3
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — do not Submit

## Preconditions
ITM-X has stock.
## Test data
M2, M1; keywords `coca 1`, `QA-AUTO`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | M2, Add Item, search `coca 1` | Only M2 items containing the string (partial-match search, O-20 as designed) |
| 2 | Add ITM-X 1, change Merchant to M1 | [A-28] Confirm, then Type, Operator and the item table are cleared; no M2 items kept |
| 3 | M1, search `QA-AUTO` | Only ITM-C1 and M1 items; no M2 items |

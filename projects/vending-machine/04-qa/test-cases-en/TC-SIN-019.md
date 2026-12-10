# TC-SIN-019 — Unit Price: empty, negative, 3 decimal places
- **Story/AC**: US-03 AC-03-07
- **Type**: Boundary / Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Add Item ITM-X (selling price 0.80). Do not Submit except in step 4.
## Test data
Unit Price: empty, `-0.01`, `0`, `0.555`; Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Empty, Add | [A-27] Uses the item price 0.80 or 0; record it |
| 2 | `-0.01` | Error; not added |
| 3 | `0.555` | Pending Q-27 (proposal: error for > 2 decimal places; no silent rounding) |
| 4 | `0`, Add, Submit (Desc `QA-AUTO-price 0`) | Created successfully; details show 0.00; ITM-X +1 |

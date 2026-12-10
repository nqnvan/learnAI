# TC-RET-005 — Write Off greater than the returned quantity, or negative
- **Story/AC**: US-06 AC-06-07
- **Type**: Boundary / Negative
- **Priority**: P2
- **Automation candidate**: No (pending Q-10)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready (only if the RET form has a Write Off field — otherwise record N/A)

## Preconditions
ITM-X; stock = T.
## Test data
RET M2, Desc `QA-AUTO-W greater than R`: R = 4 with W = 5, W = 4, W = -1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | R 4, W -1 | Not accepted (negative number) |
| 2 | R 4, W 5, Submit | Pending Q-10 (proposed: W > R error) |
| 3 | R 4, W 4 (boundary), Submit | Pending Q-10; record whether it is allowed |
| 4 | If receipts were created: **Cancel** all of them | ITM-X = T |

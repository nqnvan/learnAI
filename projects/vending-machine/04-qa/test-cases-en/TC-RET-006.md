# TC-RET-006 — Approving a RET receipt twice in a row adds stock only once
- **Story/AC**: US-06 AC-06-06
- **Type**: Negative (idempotency)
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X; stock = T.
## Test data
RET M2, Desc `QA-AUTO-double approve RET`, ITM-X Loose 5, W 0.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create the receipt | Pending; ITM-X = T |
| 2 | Open the list in 2 tabs | Both show Pending |
| 3 | Approve (double-click the confirm button) in tab 1, immediately afterwards Approve in tab 2 | Only 1 attempt succeeds; the later one reports an error or is ignored |
| 4 | ITM-X and Stock History | Stock = T + **5** (not +10); only one set of ledger rows for this receipt |

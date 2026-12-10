# TC-SIN-016 — Format and length of Batch/Invoice No.
- **Story/AC**: US-02 AC-02-09
- **Type**: Boundary / Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X; stock = T.
## Test data
LS-05 (50), LS-06 (51) in `04-qa/test-data/long-strings.md`; `QA-AUTO INV#1`. Purchase In M2, Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | No. = LS-05, Submit | Pending Q-27 (proposal: created successfully); the list shows it in full, the table does not break |
| 2 | No. = LS-06 | Pending Q-27 (proposal: length error) |
| 3 | No. = `QA-AUTO INV#1` | Pending Q-27 (proposal: format error) |
| 4 | ITM-X stock | T + number of receipts created; no 500 error at any step |

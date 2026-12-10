# TC-SIN-018 — Clicking Submit twice creates only one Stock In receipt
- **Story/AC**: US-02 AC-02-16
- **Type**: Negative (idempotency)
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X; stock = T. Network throttling "Slow 3G" may be enabled in DevTools.
## Test data
Purchase In M2, No. empty, Desc `QA-AUTO-double submit`, ITM-X Loose 3.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Double-click Submit | The button locks after the first click or only 1 request succeeds |
| 2 | Filter the list by M2, find the Desc/time just created | Exactly **1** receipt |
| 3 | ITM-X stock | T + **3** (not +6) |

# TC-MER-004 — Submitting an already-open form after the merchant's warehouse has been turned off
- **Story/AC**: US-12 AC-12-10
- **Type**: Negative
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06)**

## Preconditions
A test merchant that is allowed to be turned off.
## Test data
Purchase In, 1 item, Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Tab 1 opens a filled-in Stock In form; tab 2 turns Inventory Support off | — |
| 2 | Tab 1 Submit | Server rejects, reports that the merchant does not support warehouse; no receipt is created |

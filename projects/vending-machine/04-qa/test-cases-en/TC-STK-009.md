# TC-STK-009 — Expired / Expiring soon labels on Warehouse Stock
- **Story/AC**: US-10 AC-10-05
- **Type**: UI / Boundary
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready (after CP1, before ST-19)

## Preconditions
CP1; run date 2026-12-06.
## Test data
Sn-a (2026-12-04), C2 (2026-12-13, exactly 7 days), C1 (2027-06-30).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | ITM-S Warehouse Stock | Total **162** including the expired batch; Expired label on Sn-a: pending Q-11 |
| 2 | ITM-C | "Expiring soon" label on C2: pending Q-11 (proposed ≤ 7 days, including the 7th day); no label on C1 |
| 3 | Record the expiry date format | Matches the entered date, not off by 1 day due to time zone (pass/fail immediately) |

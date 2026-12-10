# TC-SIN-021 — The list shows Remaining; details show Received and Remaining (O-04)
- **Story/AC**: US-05 AC-05-06, AC-05-07, AC-05-09; US-10 AC-10-06
- **Type**: Positive / UI
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run after CP3 — ST-28)

## Preconditions
The dataset chain has reached CP3.
## Test data
IN-01, IN-02, IN-03, IN-04.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | M2 list, receipt IN-02 `QA-AUTO-INV-L001` | ITM-S shows Remaining: **0** (Exp 12-04) and **25** (Exp 01-31); Status Completed |
| 2 | Receipt IN-03 (auto-generated number) | ITM-A **0 pcs**, Status still **Completed** |
| 3 | Receipts IN-01 / IN-04 | ITM-C **240** / **36**. IN-01 (C1) does not depend on Q-10. IN-04 (C2): 36 if RT-01 creates a separate batch; **51** (W=0: 56) if RT-01 is merged into C2 because of the same expiry 2026-12-13 — Pending Q-10b, record the actual number |
| 4 | Open IN-02 details (if available) | [A-25, Pending Q-25] Received **102**/**60**, Remaining **0**/**25**; shows creator, creation time. If details only show Remaining → record that there is no longer anywhere to see the originally received quantity |

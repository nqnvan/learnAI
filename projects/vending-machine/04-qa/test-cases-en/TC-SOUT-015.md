# TC-SOUT-015 — Allocation exceeding one batch's stock (boundary avail = 2) and taking the rest of the batch (OUT-09)
- **Story/AC**: US-08 AC-08-08
- **Type**: Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-20b (steps 1-3), ST-27, ST-28 (steps 4-6)

## Preconditions
Steps 1-3: ITM-S = 32 (Sn-a 2, Sn-b 30). Step 4: ITM-S = 27 (Sn-a 2, Sn-b 25).
## Test data
OUT-09: Write Off, demo01, ITM-S 2 from Sn-a, Desc `QA-AUTO-Dispose of the remaining 2 expired packs`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Write Off ITM-S, Required 3, Sn-a = 3 (item total 32 is still enough) | Error on the Sn-a row; cannot Add |
| 2 | Sn-a = 2 | Valid (do not Submit) |
| 3 | Leave the form | ITM-S 32 |
| 4 | (after ST-26) Create OUT-09 | Pending |
| 5 | Approve | Completed; ITM-S **25**: Sn-a **0** (hidden or Rem 0), Sn-b **25** |
| 6 | Stock Out Add (do not Submit), Batch Selection ITM-S | Sn-a is gone or avail 0, cannot be selected |

# TC-SOUT-010 — Write Off an expired batch (OUT-05)
- **Story/AC**: US-07 AC-07-09; US-08 AC-08-06; US-09 AC-09-06
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-19, ST-20

## Preconditions
ITM-S = 132 (Sn-a 102 Exp 2026-12-04, Sn-b 30).
## Test data
OUT-05: Write Off, demo01, ITM-S 100 from Sn-a, Desc `QA-AUTO-Dispose of snacks expired 2026-12-04`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add Item ITM-S, Batch Selection | Sn-a **can be selected**, avail **102**; Sn-b 30. Record whether there is an Expired label and whether Sn-a is listed first [A-11, Pending Q-11] |
| 2 | Allocate Sn-a 100, Submit | Pending; ITM-S 132 |
| 3 | Approve | Completed |
| 4 | Item Management ITM-S | Stock **32**: Sn-a **2**, Sn-b **30** |
| 5 | Stock History ITM-S | Write Off **100** (negative), Receipt # OUT-05 number |

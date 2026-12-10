# TC-SOUT-009 — Write Off damaged goods and Approve (OUT-03)
- **Story/AC**: US-09 AC-09-06; US-07 AC-07-07
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-15, ST-16

## Preconditions
CP2: ITM-C = 297 (or 302 if W=0, or the actual value = T after ST-14); C1 246.
## Test data
OUT-03: Write Off, demo01, ITM-C 6 from C1, Desc `QA-AUTO-Damaged due to dented carton during transport`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create OUT-03 | Pending; ITM-C = T |
| 2 | Approve | Completed |
| 3 | Item Management ITM-C | Stock **T − 6** (Q-10 proposal: **291**; W=0: 296); C1 **240** (immediate pass/fail: C1 decreases by exactly 6); C2 36 (or 51 if RT-01 has been merged into C2 — Pending Q-10b) |
| 4 | Stock History ITM-C | Write Off row **6** (negative [A-25]), Receipt # = OUT-03 number; record Collected By (proposal: demo01) |

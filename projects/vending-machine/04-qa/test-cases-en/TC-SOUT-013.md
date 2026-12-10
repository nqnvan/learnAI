# TC-SOUT-013 — Auto-allocate a Required Quantity exceeding one batch (FEFO)
- **Story/AC**: US-08 AC-08-04
- **Type**: Positive / Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (after CP1, before ST-06) — **do not Submit**

## Preconditions
CP1: ITM-C C1 246, C2 96.
## Test data
Required Quantity 96, 100.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Withdraw, ITM-C, Required 100, no manual batch selection | Record whether it auto-allocates. Pending Q-11 (proposal: **C2 = 96, C1 = 4**) |
| 2 | Required 96 | Pending Q-11 (proposal: C2 = 96, C1 = 0) |
| 3 | Σ of allocations in every case | = Required Quantity (counts for pass/fail); no batch exceeds avail |
| 4 | Manual allocation not matching the total (Required 100, C2 = 90, C1 = 0), Add | Blocked: total allocation ≠ Required (or Required is clearly updated automatically — record) |
| 5 | Leave the form | No new receipt; ITM-C 342 |

# TC-SOUT-003 — Operator list by merchant
- **Story/AC**: US-07 AC-07-05; US-14 AC-14-06
- **Type**: Positive / Security (data scope)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Admin; Stock Out Add form (do not Submit).
## Test data
M2, M1; OP = `demo01`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | M2, open Operator, copy the whole list | Contains `demo01`. Record: is `merchant-demo-2`, `— None —` present? [A-14, Pending Q-14] |
| 2 | Cross-check each user's merchant/group against Users (view only) | No users of another merchant outside the group managing M2; no locked users [A-14] |
| 3 | Switch to M1, open Operator, copy the list | No `merchant-demo-2`; record OP-M1 in DS section 1.1. Whether `demo01` is present or not: record, cross-check with Users |

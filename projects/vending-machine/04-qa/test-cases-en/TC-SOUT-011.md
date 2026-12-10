# TC-SOUT-011 — Withdraw / custom type must not take an expired batch (O-13)
- **Story/AC**: US-08 AC-08-05; US-07 AC-07-09
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run immediately before ST-17, ITM-S = 162) — **do not Submit**

## Preconditions
ITM-S: Sn-a 102 (expired 2026-12-04), Sn-b 60.
## Test data
M2, demo01; types Withdraw and TY-OUT.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Type Withdraw, Add Item ITM-S, Batch Selection | Pending Q-11 (proposal A-11: Sn-a labelled Expired, cannot be selected; avail for Stock Out = **60**). O-13: currently it may allow selection, avail 162 |
| 2 | Try Required 61 | Pending Q-11 (proposal: block). Record whether the system takes Sn-a automatically |
| 3 | Try manual allocation Sn-a = 1, click Add | Pending Q-11 (proposal: not allowed) |
| 4 | Repeat step 1 with TY-OUT | Same as Withdraw |
| 5 | Leave the form without Submit | ITM-S still 162, no new receipt |

# TC-SOUT-020 — Completed/Cancelled SO has no more actions
- **Story/AC**: US-09 AC-09-10, AC-09-11
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (after ST-16)

## Preconditions
OUT-01 Completed, OUT-02 Cancelled. Record the ITM-C stock = T.
## Test data
OUT-01, OUT-02.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | OUT-01 list and detail | No Approve/Cancel/Edit/Delete [A-24] |
| 2 | OUT-02 list and detail | As above; Status Cancelled |
| 3 | ITM-C | = T |

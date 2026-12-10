# TC-RET-004 — Completed/Cancelled Stock In receipts cannot be Approved/Cancelled again
- **Story/AC**: US-06 AC-06-05; US-05 AC-05-04
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (after ST-14)

## Preconditions
RT-01 Completed, RT-02 Cancelled, IN-01 Completed. Record current ITM-C stock = T.
## Test data
RT-01, RT-02, IN-01.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | View the 3 receipts in the list and in detail | No Approve/Cancel/Edit/Delete buttons [A-24] |
| 2 | Open 2 tabs, both showing the same Pending RET receipt (use the auxiliary receipt in Notes): Cancel in tab 1, then Approve in tab 2 (without reloading) | Tab 2 reports a status error; the receipt stays Cancelled; the stock of the receipt's item does not change |
| 3 | ITM-C | = T |

## Notes
Step 2 uses an auxiliary receipt: RET M2, ITM-X Loose 2, Desc `QA-AUTO-stale tab`.

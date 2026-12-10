# TC-SIN-012 — Submit a Stock In receipt with no items
- **Story/AC**: US-02 AC-02-10; US-03 AC-03-12
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Stock In Add; record the total number of M2 receipts = N.
## Test data
M2, Purchase In, Date today, Desc `QA-AUTO-no item`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Fill in the header, Submit | `Please add at least 1 item to submit.` |
| 2 | Add ITM-X Loose 1, delete the line, Submit | Same message |
| 3 | M2 Stock In list | Total still = N |

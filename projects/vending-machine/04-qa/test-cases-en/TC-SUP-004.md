# TC-SUP-004 — Add Supplier with Merchant left empty (O-24)
- **Story/AC**: US-01 AC-01-03, AC-01-04 (O-24)
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Logged in as admin, on Suppliers; record the total number of suppliers = N.
## Test data
Merchant: left empty; Code `QA-AUTO-SUP-NOMER`; Name `QA-AUTO NCC không merchant`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add Supplier, do not select a Merchant, enter Code + Name, save | Pending Q-26/Q-28 (proposed: "Merchant is required" error, not saved). Mandatory under every option: no 500 error, no hung dialog |
| 2 | Reload the list | Per the proposal: total = N. If it was saved: record the values in the Merchant / Merchant Group columns of the new row |
| 3 | (only if saved) Open Stock In Add, select M2 then M1, open Supplier | A supplier without a merchant must **not** appear in a merchant's dropdown (if it does → log a data-scope bug) |
| 4 | (only if saved) Edit that row, turn Active off | Can be saved; Status = Inactive |

## Notes
O-24: Merchant in the Add dialog has no `*`.

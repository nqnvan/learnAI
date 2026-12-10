# TC-SUP-002 — Supplier Code and Supplier Name left empty / whitespace only
- **Story/AC**: US-01 AC-01-04
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Logged in as admin, on `/CMS/inventory/suppliers`. Record the current number of suppliers of merchant-demo-2 = N.
## Test data
Merchant `merchant-demo-2`. Valid Code `QA-AUTO-SUP-NEG1`; valid Name `QA-AUTO NCC negative`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add Supplier: Code empty, valid Name, save | Not saved (button disabled or required-field error at Code) |
| 2 | Valid Code, Name empty, save | Not saved, error at Name |
| 3 | Code = 3 spaces, valid Name | Not saved, error at Code |
| 4 | Valid Code, Name = 3 spaces | Not saved, error at Name |
| 5 | Close the dialog, reload the list | Number of M2 suppliers still = N; no row with empty Code/Name |

## Notes
If steps 3/4 can be saved → log a bug, rename the junk row's Name to `QA-AUTO rác` and set Active = off.

# TC-SCOPE-003 — Group account accesses inventory URLs directly (O-21)
- **Story/AC**: US-14 AC-14-02, AC-14-04; US-13 AC-13-03
- **Type**: Security (authorization)
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`; lead added step 5b)
- **Author**: qa-test-designer
- **Execution**: Ready — read-only; expectations Pending Q-21/Q-22

## Preconditions
Group account `grouptest` (details in `.secrets/uat-credentials.env`). This group does not yet have any inventory-enabled merchant.
## Test data
URL: `/CMS/inventory`, `/CMS/inventory/add`, `/CMS/inventory/suppliers`, `/CMS/inventory/sellout/list`, `/CMS/inventory/sellout/add`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Log in, record the Inventory menu | Earlier observation: only Item Management |
| 2 | Open the 5 URLs one by one | Pending Q-21/Q-22. Earlier observation: accessible (suspected O-21; merchant accounts are blocked) |
| 3 | All lists, filters, Merchant/Supplier dropdowns | Immediate pass/fail: shows **no** records of M1/M2 or of merchants outside the group (`QA-AUTO-INV-C001`, SUP-N not visible) |
| 4 | DevTools Network: record the status of `/w/warehouse/receipt/list`, `/w/supplier/list`, `/w/warehouse/sellout/manage` | Pending Q-21 (earlier observation: 200, empty) |
| 5 | Add Supplier / Stock In Add: open the form, view Merchant | No merchant can be selected; **do not save** anything |
| 5b | (Added by qa-lead) Before switching accounts, in the admin session copy the detail URLs of IN-01 and OUT-01 (M2, `QA-AUTO-` receipts). With the group account: paste that URL **as is** into the address bar — do not modify the ID, do not try other IDs | Pending Q-22 (proposal: blocked / no data). Immediate pass/fail: M2 receipt details are not shown. If data is shown → stop, take a screenshot, log a bug (High/Critical), report to the project owner; take no further action |
| 6 | Log out, log back in as admin | — |

## Notes
Do not call write APIs manually (pentest not yet authorised — Q-03). The group account must not click Save/Submit/"+ Create new type…" on any form.

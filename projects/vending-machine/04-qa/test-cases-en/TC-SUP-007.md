# TC-SUP-007 — Supplier list: filtering, empty state, no delete button
- **Story/AC**: US-01 AC-01-01, AC-01-02, AC-01-09
- **Type**: UI / Positive
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
TC-SUP-001, TC-SUP-003 have been run.
## Test data
Existing suppliers: M1 `coca`, `aquafina`; M2 `coca cola`, `pepsi`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Filter Merchant = `merchant-demo-2` | Only M2 suppliers (including `coca cola`, `pepsi`, SUP-N); no `coca`, `aquafina` |
| 2 | Filter Supplier Name = `coca cola` | Only returns suppliers whose name contains `coca cola` (M2) |
| 3 | Filter Status = Active then Inactive | Each time only rows with that Status |
| 4 | Supplier Name = `QA-AUTO-khong-ton-tai-zzz` | Empty state, no errors |
| 5 | Clear the filters | The full list returns |
| 6 | Check the Action column and the Edit dialog | No Delete button (AC-01-09: cannot be deleted via the UI; only set Inactive) |

## Notes
Merchant Group filter: check by selecting M2's group → only suppliers of the merchants in that group.

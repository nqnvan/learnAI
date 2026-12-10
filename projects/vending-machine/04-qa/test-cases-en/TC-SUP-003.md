# TC-SUP-003 — Duplicate Code/Name within the same merchant; duplicates across two merchants
- **Story/AC**: US-01 AC-01-05
- **Type**: Negative / Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-00d

## Preconditions
TC-SUP-001 passed (SUP-N exists on M2).
## Test data
SUP-N, SUP-N1 (DS section 1.3).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add: M2, Code `QA-AUTO-SUP-LC02`, Name ` qa-auto phân phối lion city ` (lowercase, with leading/trailing spaces) | Pending Q-26 (proposed: duplicate Name error, not saved) |
| 2 | Add: M2, Code `qa-auto-sup-lc01` (lowercase), Name `QA-AUTO NCC trùng code` | Pending Q-26 (proposed: duplicate Code error, not saved). If the backend returns an error, the message must state the reason clearly, not a 500 error/blank message |
| 3 | Add: **M1** `merchant-demo-1`, Code `QA-AUTO-SUP-LC01`, Name `QA-AUTO Phân phối Lion City` | Saved successfully (the same Code + Name on a different merchant is allowed) — this is SUP-N1 |
| 4 | Filter Supplier Name `QA-AUTO Phân phối Lion City`, Merchant empty | At least 2 rows shown: one M2, one M1 |

## Notes
If steps 1/2 can be saved: record the behaviour, set the extra row to Active = off.

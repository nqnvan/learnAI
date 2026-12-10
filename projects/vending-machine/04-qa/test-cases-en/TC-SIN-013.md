# TC-SIN-013 — Manually entering a duplicate Batch/Invoice No. within the same merchant
- **Story/AC**: US-02 AC-02-07
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run after ST-01)

## Preconditions
IN-01 has been created. Record ITM-X stock = T.
## Test data
Purchase In M2, Date today, Desc `QA-AUTO-duplicate receipt number`, ITM-X Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | No. = `QA-AUTO-INV-C001`, Submit | [A-13, Pending Q-13] Duplicate number error, not saved; ITM-X = T |
| 2 | No. = `qa-auto-inv-c001`, Submit | Same as above (case-insensitive) |
| 3 | If any step creates a receipt | Log a bug; check that ITM-C is still unchanged, and whether the two receipts with the same number mix up batches/Stock History |
| 4 | Filter the M2 list by `QA-AUTO-INV-C001` | Per the proposal: exactly 1 receipt (IN-01) |

## Notes
The same number on a **different merchant** is checked in TC-SCOPE-002 (IN-M1).

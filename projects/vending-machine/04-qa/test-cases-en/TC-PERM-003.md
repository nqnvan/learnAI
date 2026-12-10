# TC-PERM-003 — No Create Supplier / Manage Types permission
- **Story/AC**: US-01 AC-01-10; US-04 AC-04-08; US-13 AC-13-06
- **Type**: Security / Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06, Q-21)**

## Preconditions
`QA-AUTO-` user lacking Create Supplier and Can manage Stock In/Out Types.
## Test data
Supplier `QA-AUTO-SUP-PERM`; type `QA-AUTO perm type`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Suppliers | No Add button; creation via API is rejected |
| 2 | Edit Supplier / toggle Active | Pending Q-21 (O-19) |
| 3 | Type dropdown | No `+ Create new type…`; API is rejected |

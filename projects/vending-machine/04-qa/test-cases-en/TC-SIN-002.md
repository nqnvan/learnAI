# TC-SIN-002 — Selecting Type before a Merchant is selected; Type depends on Merchant
- **Story/AC**: US-02 AC-02-03, AC-02-04
- **Type**: Negative / Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Admin, open a new Stock In form (no Merchant selected yet).
## Test data
M2, M1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Click the Type field | Toast `Please choose a Merchant first.`; the type list does not open |
| 2 | Select M2, open Type | `Purchase In`, `Operator Return`, M2 custom types, `+ Create new type…` |
| 3 | Select an M2 custom type, change Merchant to M1 | Type is cleared or does not keep the M2 type |
| 4 | Open Type with M1 | No M2 custom types |

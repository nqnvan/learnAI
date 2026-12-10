# TC-SOUT-021 — Required Quantity = 0, negative, decimal, text
- **Story/AC**: US-08 AC-08-09
- **Type**: Negative / Boundary
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — do not Submit except in step 3

## Preconditions
ITM-X stock T ≥ 2.
## Test data
`0`, `-1`, `1.5`, `abc`; valid boundary `1`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Enter 0, -1, 1.5, abc in turn into Required Quantity and into the batch allocation box | Not accepted/error shown; no Add |
| 2 | Required 1 | Valid |
| 3 | If an invalid value gets Added: Submit (Desc `QA-AUTO-invalid qty`) | Must be blocked. If it can be created: log a bug, Cancel the receipt, ITM-X stock = T |

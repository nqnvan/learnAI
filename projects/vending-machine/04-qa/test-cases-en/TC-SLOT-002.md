# TC-SLOT-002 — Edit slot, Reset All Sold Count, Notification Setting when inventory is enabled
- **Story/AC**: US-16 AC-16-01, AC-16-03, AC-16-04, AC-16-06
- **Type**: Positive (regression)
- **Priority**: P1
- **Automation candidate**: No (configuration)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06)**

## Preconditions
Permission to edit slot/Notification on an M2 test machine.
## Test data
`QA-AUTO` item assigned to a slot.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Edit Item, Capacity 10, Alert Level 3, save | Saved correctly; Warehouse Stock unchanged |
| 2 | Reset All Sold Count | Sold Quantity = 0; Warehouse Stock, batch, History unchanged [A-19] |
| 3 | Trial sales transaction (device needed) | No "sale" row in Stock History [A-19] |
| 4 | Save the low-slot alert configuration | Saves and works as before |

## Notes
Also covers AC-15-10/AC-15-11 (deleting an item assigned to a slot/Validator Program) when permitted.

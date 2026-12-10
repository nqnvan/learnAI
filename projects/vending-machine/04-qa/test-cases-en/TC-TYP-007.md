# TC-TYP-007 — Edit/delete type: system types are immutable, record whether there is a type management screen
- **Story/AC**: US-04 AC-04-09, AC-04-11
- **Type**: UI
- **Priority**: P3
- **Automation candidate**: No (survey)
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Admin; TC-TYP-002 passed.
## Test data
M2.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open the Type dropdown (Stock In/Out), search the Inventory menu for a type management screen | Record whether there are edit/delete buttons |
| 2 | System types `Purchase In`, `Operator Return`, `Withdraw`, `Write Off` | No edit/delete actions |
| 3 | If a used custom type (TY-IN) can be edited/deleted | Pending Q-20 (proposed: deletion is blocked). **Do not delete**, only record the confirmation box |

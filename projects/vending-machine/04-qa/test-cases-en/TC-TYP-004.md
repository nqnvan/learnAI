# TC-TYP-004 — Invalid type names: empty, 50/51 characters, duplicate name
- **Story/AC**: US-04 AC-04-04, AC-04-05, AC-04-06
- **Type**: Negative / Boundary
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06 (steps 4, 7 removed)
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
TC-TYP-002 passed. Stock In Add, M2.
## Test data
`04-qa/test-data/long-strings.md`: LS-01 (50), LS-02 (51). (LS-10 is not used on UAT — see step 7.)
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Create type with an empty name | Not saved (button disabled or required-field error) |
| 2 | Name = 3 spaces | Not saved |
| 3 | Name ` qa-auto điều chuyển nội bộ ` | Pending Q-20 (proposed: duplicate error) |
| 4 | ~~Name `purchase in`~~ — **Not run** (qa-lead 2026-12-06): if the system does not block it, M2 would permanently keep a type **without the `QA-AUTO` prefix** with the same name as a system type (types cannot be deleted) → goes beyond the Q-06 condition (test data must be marked `QA-AUTO-`) and would confuse other users. Run only with the project owner's written consent | `Blocked (Q-06)` |
| 5 | Name LS-01 (50) | Pending Q-20 (proposed: saved) |
| 6 | Name LS-02 (51) | Pending Q-20 (proposed: length error) |
| 7 | ~~Name LS-10~~ — **Not run** (qa-lead 2026-12-06): LS-10 (`m` × 51) has no `QA-AUTO` prefix and cannot be deleted; the length purpose is already covered by step 6 (LS-02), and O-08 already has evidence from exploration | — |
| 8 | Open Type, count the new types produced by this TC | No type with an empty/whitespace name; record the list of types accidentally created (cannot be deleted → record in DS section 6) |

## Notes
Steps 1, 2, 8 are pass/fail immediately. Steps 3-7 collect actual behaviour.

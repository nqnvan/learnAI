# TC-PERM-002 — Matrix of each warehouse permission: menu, button, URL, API
- **Story/AC**: US-13 AC-13-02, AC-13-03, AC-13-04, AC-13-05
- **Type**: Security
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-06, Q-21)**

## Preconditions
Allowed to create `QA-AUTO-` Access Levels/Users on M2.
## Test data
Matrix P-01..P-11 (PRD section 7).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Turn each permission on/off, save, reload | The state is kept correctly |
| 2 | User lacking P-xx: menu, button, URL, API | Hidden; URL blocked; API 401/403 |
| 3 | User with only P-xx | Only the P-xx function |
| 4 | Default values by role | Pending Q-21 |

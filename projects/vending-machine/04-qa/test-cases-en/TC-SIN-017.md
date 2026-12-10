# TC-SIN-017 — Description too long and containing HTML/script
- **Story/AC**: US-02 AC-02-17
- **Type**: Boundary / Security
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
ITM-X.
## Test data
LS-07, LS-08 (`04-qa/test-data/long-strings.md`); XS-01, XS-02 (`04-qa/test-data/unicode-strings.md`). Purchase In M2, Loose 1.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Description = LS-07, Submit | Pending Q-27 (proposal: created successfully) |
| 2 | Description = LS-08 | Pending Q-27 (proposal: length error); no 500 error |
| 3 | ~~Description = XS-01, Submit; then XS-02~~ — **Blocked (Q-03)** (qa-lead 2026-12-06): an XSS payload stored permanently on a Completed receipt (cannot be deleted) = active security test, no scope yet | Not run |
| 4 | View the list, details and Stock History of the receipt from step 1 | The LS-07 string is shown in full, the table does not break |

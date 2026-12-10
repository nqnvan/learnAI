# TC-SUP-005 — Length, Unicode and XSS in Supplier Code/Name
- **Story/AC**: US-01 AC-01-06 (the email/phone part does not apply — the UI has no such fields, O-23)
- **Type**: Boundary / Security
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Logged in as admin, on Suppliers.
## Test data
`04-qa/test-data/long-strings.md`: LS-03, LS-04, LS-09. `04-qa/test-data/unicode-strings.md`: UC-01, UC-04, XS-01. Merchant M2; Code in turn `QA-AUTO-SUP-B1`..`B5`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Name = LS-03 (100), save | Pending Q-26 (proposed: saved, all 100 characters displayed, table not broken) |
| 2 | Name = LS-04 (101) | Pending Q-26 (proposed: length error). Must not return a 500 error or be silently truncated |
| 3 | Code = LS-09 (101), Name `QA-AUTO code dài` | Pending Q-26; no 500 error, no silent truncation |
| 4 | Name = UC-01, then UC-04 | Saved and displayed intact (UC-01: record whether NBSP is trimmed) |
| 5 | ~~Name = XS-01~~ — **Blocked (Q-03)** (qa-lead 2026-12-06): permanently storing an XSS payload on the shared UAT (suppliers cannot be deleted) is active security testing, and there is no `04-qa/security/scope.md` yet | Not run |
| 6 | Turn Active off for every supplier created in this TC | Status Inactive |

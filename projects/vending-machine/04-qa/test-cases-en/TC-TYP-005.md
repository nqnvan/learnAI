# TC-TYP-005 — A type name containing HTML/script must not be executed
- **Story/AC**: US-04 AC-04-07
- **Type**: Security
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: **Blocked (Q-03)** — qa-lead 2026-12-06: permanently storing an XSS payload (types cannot be deleted) on the shared UAT = active security test; awaiting authorization and `04-qa/security/scope.md`

## Preconditions
Merchant M2. Only check display on the QA-AUTO data of the permitted merchant (not a pentest).
## Test data
`04-qa/test-data/unicode-strings.md`: XS-01.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In Add, M2, Create type named XS-01 | Rejected or stored as plain text; no alert |
| 2 | (if saved) open the Type dropdown, create a Purchase-type receipt with this type and ITM-X Loose 1, Desc `QA-AUTO-XSS type` | Dropdown and receipt show it verbatim; no alert |
| 3 | View the Stock In list, Type filter, Stock History of ITM-X | Shown verbatim; no alert on any screen |

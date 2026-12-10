# TC-SIN-015 — Merchant is required on Stock In (O-02, O-17)
- **Story/AC**: US-02 AC-02-05
- **Type**: Negative / UI
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
New Stock In form.
## Test data
Desc `QA-AUTO-missing merchant`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Observe the Merchant label | [A-28] Has `*` (currently does not — O-02; Stock Out has `Merchant *`) |
| 2 | Do not select Merchant, Submit | Clear error on Merchant; no receipt created; no 500 error |

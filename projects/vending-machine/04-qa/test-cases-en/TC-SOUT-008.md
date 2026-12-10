# TC-SOUT-008 — Cancel a Pending Stock Out receipt: stock unchanged, reservation released (OUT-02)
- **Story/AC**: US-09 AC-09-05; US-08 AC-08-11; US-10 AC-10-04
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-10

## Preconditions
OUT-02 Pending.
## Test data
OUT-02.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Cancel OUT-02, confirm | Status **Cancelled**; Approve/Cancel buttons gone |
| 2 | Item Management ITM-C | Stock **282**; C1 **246**, C2 **36** |
| 3 | Stock History ITM-C | No effective −40 row — Pending Q-10c (if there is a row: record how it is marked, the figures) |
| 4 | New Stock Out Add (do not Submit), Batch Selection ITM-C | C1 avail **246**, total **282** |

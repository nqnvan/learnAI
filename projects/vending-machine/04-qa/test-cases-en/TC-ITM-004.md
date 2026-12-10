# TC-ITM-004 — Deleting an item that still has Warehouse Stock > 0 must be blocked
- **Story/AC**: US-15 AC-15-04, AC-15-07
- **Type**: Negative
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run at the end of the session, after every TC that uses ITM-X)

## Preconditions
ITM-X (sandbox) has Warehouse Stock > 0. Record stock quantity = T and number of Stock History rows = H.
## Test data
ITM-X. **Do not** perform this on ITM-C/A/S.
## Steps
| # | Step | Expected result |
|---|---|---|
| 0 | Edit ITM-X, look at the Merchant field, **do not Save**, close | [A-18, pending Q-18] Merchant is locked. If it can be changed: record it (do not save) |
| 1 | Item Management, click Delete on ITM-X, confirm | [A-18, pending Q-18] Blocked, the message states the reason: stock remains |
| 2 | Reload the list | ITM-X is still there; Warehouse Stock = T; Stock History = H rows |
| 3 | (if step 1 managed to delete) Open the Stock In list filtered by `QA-AUTO-INV-X001`; open Stock Out Add and search ITM-X | Record: whether old receipts still show the item name; whether the item is still selectable; where stock T went. Log a High severity bug (stock trace lost) |

# TC-TYP-006 — Stock History records the correct custom type name and the correct direction of effect
- **Story/AC**: US-04 AC-04-10; US-11 AC-11-02; US-09 AC-09-07
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready (run after ST-24)

## Preconditions
IN-05 and OUT-07 (Approve) are done.
## Test data
ITM-A; DS section 5.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock History of ITM-A | 4 rows: Purchase In +60; `QA-AUTO Điều chuyển nội bộ` +24; Withdraw −60; `QA-AUTO Điều chuyển nội bộ` −6 [signs per A-25] |
| 2 | Compare the +24 row with receipt IN-05 | Receipt # = auto-generated number of IN-05; Supplier empty |
| 3 | Compare the −6 row with receipt OUT-07 | Receipt # = number of OUT-07; Collected By = demo01 |
| 4 | Warehouse Stock of ITM-A | 18 (IN adds, OUT subtracts) |
| 5 | Whether the two types with the same name but different directions can be told apart in Stock History | Distinguishable by the Quantity sign or Receipt # (SI/SO) |

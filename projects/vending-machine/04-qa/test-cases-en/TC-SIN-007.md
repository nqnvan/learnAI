# TC-SIN-007 — Stock in with a custom type, loose quantity only (no cartons) (IN-05)
- **Story/AC**: US-03 AC-03-03; US-02 AC-02-11; US-04 AC-04-10
- **Type**: Boundary / Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-05

## Preconditions
TY-IN has been created; ITM-A stock 60.
## Test data
DS IN-05: 2026-12-04 09:30, Type TY-IN, Supplier None, No. empty, Desc `QA-AUTO-Receive transfer from secondary warehouse`; ITM-A 0.55, Carton 0, UPC empty, Loose 24, Exp 2027-05-31.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Add Item: Carton 0, UPC empty, Loose 24 | Total **24**, Add succeeds (if UPC is required when Carton = 0 → record it, enter UPC 12) |
| 2 | Submit | **Completed** [A-15]; number `SI-yyyyMMdd-nnnn` = the next number after IN-03 if created on the same day |
| 3 | Stock In list | Type `QA-AUTO Điều chuyển nội bộ`, Supplier empty |
| 4 | Item Management ITM-A | Stock **84**: A1 Rem 60, A2 Rem 24 (same Exp 2027-05-31) |
| 5 | Stock History ITM-A | One more row `QA-AUTO Điều chuyển nội bộ` **+24** |

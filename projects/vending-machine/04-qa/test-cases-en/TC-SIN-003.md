# TC-SIN-003 — Purchase In by carton + loose with a manually entered invoice number (IN-01)
- **Story/AC**: US-02 AC-02-11; US-03 AC-03-02, AC-03-10, AC-03-13; US-10 AC-10-03
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-01

## Preconditions
ITM-C stock 0 (TC-ITM-001).
## Test data
DS section 2, IN-01: M2, Purchase In, 2026-11-30 08:30, Supplier `coca cola`, No. `QA-AUTO-INV-C001`, Desc `QA-AUTO-Receive Coca batch 1 by carton`; ITM-C: Unit Price 0.85, Carton 10, Unit Per Carton 24, Loose 6, Exp 2027-06-30.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Stock In Add, fill in the header exactly as in the data | The form accepts the past values |
| 2 | Add Item, search `QA-AUTO Coca`, enter Unit Price, Carton, UPC, Loose, Expiry | Total Quantity automatically shows **246**; the Total field cannot be edited manually [formula A-27] |
| 3 | Add, then Submit | Success; receipt `QA-AUTO-INV-C001`, Status **Completed** [A-15] |
| 4 | Stock In list, filter Batch No. `QA-AUTO-INV-C001`, Merchant M2 | 1 row: Receipt Date 30/11/2026 08:30, Supplier `coca cola`, Type Purchase In, ITM-C **246**, Exp 2027-06-30, Performed By = logged-in user |
| 5 | Item Management, ITM-C | Warehouse Stock **246**; 1 batch `QA-AUTO-INV-C001` Rem **246**, Exp 2027-06-30 |
| 6 | Stock History ITM-C | 1 row: Purchase In, **+246**, Receipt # `QA-AUTO-INV-C001`, Supplier `coca cola`, Collected By empty; record the displayed Date |

## Notes
Fill in DS section 6.

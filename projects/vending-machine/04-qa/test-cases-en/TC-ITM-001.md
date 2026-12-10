# TC-ITM-001 — Create a new item on a warehouse-enabled merchant: Warehouse Stock = 0, selectable in Stock In
- **Story/AC**: US-15 AC-15-01; US-10 AC-10-01; US-03 AC-03-01
- **Type**: Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Author**: qa-test-designer
- **Execution**: Ready · Chain: ST-00b, ST-00d

## Preconditions
Logged in as admin. No item with a name starting with `QA-AUTO` that clashes with the dataset exists yet.
## Test data
DS section 1.2: ITM-C, ITM-A, ITM-S, ITM-X (M2); ITM-C1 (M1). Name/SKU/price/Description values exactly as in the table.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | `/CMS/machine/items` → add ITM-C (M2). For other mandatory fields not in DS: enter the minimum value and record it | Saved successfully; record whether SKU `899QA...` is accepted (if not → use the fallback SKU in DS 1.2) |
| 2 | Filter Merchant M2, search `QA-AUTO Coca` | ITM-C is present, price 1.50, **Warehouse Stock = 0**, no batch |
| 3 | Create ITM-A (1.20), ITM-S (2.00), ITM-X (0.80) the same way | All 3 appear, Warehouse Stock = 0 for each item |
| 4 | Click Stock History of ITM-C | Empty table (0 rows) |
| 5 | Create ITM-C1 on M1 (same name as ITM-C) | Can be saved; Warehouse Stock = 0; M2 still has only 1 item with this name |
| 6 | Stock In Add, Merchant M2, Add Item, search `QA-AUTO` | Returns ITM-C, ITM-A, ITM-S, ITM-X; does not return ITM-C1 (do not Submit) |

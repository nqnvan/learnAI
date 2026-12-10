# TC-SIN-001 — Stock In Add form: all fields present and Merchant contains only inventory-enabled merchants
- **Story/AC**: US-02 AC-02-01, AC-02-02; US-12 AC-12-04
- **Type**: UI / Positive
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready

## Preconditions
Log in as admin.
## Test data
Merchants with inventory: `merchant-demo-1`, `merchant-demo-2`. Comparison merchant: pick 1 merchant in Merchant List that has Inventory Support turned off (record its name; view only, do not turn it on).
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Open `/CMS/inventory/add` | Has Merchant, Type `*`, Batch/Invoice No., Date `*`, Time `*`, Supplier (default None), Description, item table, Add Item, Submit |
| 2 | Record the default values of Date, Time | Date = today, Time ≈ current time [A-25] |
| 3 | Open the Merchant dropdown | Has `merchant-demo-1`, `merchant-demo-2`; does **not** have the merchant with Inventory Support turned off |
| 4 | Leave the form without Submit | No new receipt |

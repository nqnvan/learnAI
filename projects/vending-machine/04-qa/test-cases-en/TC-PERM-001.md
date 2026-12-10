# TC-PERM-001 — WAREHOUSE and ITEM permission groups in Access Level (view only)
- **Story/AC**: US-13 AC-13-01, AC-13-10
- **Type**: UI
- **Priority**: P2
- **Automation candidate**: Yes
- **Review status**: In Review
- **Author**: qa-test-designer
- **Execution**: Ready — read-only, **do not click Save**

## Preconditions
Admin.
## Test data
Any access level.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | `/CMS/user/accesslevel/manage` → Edit | The WAREHOUSE group has exactly 10 permissions: View Warehouse Receipt, Create Sell-In Receipt, View Inventory Transaction of Item, View Supplier, Create Supplier, Can view Sell Out list, Can create new Sell Out, Manage Van Return Receipts, Approve Sell-Out Receipts, Can manage Stock In/Out Types; there is an ITEM group (record the permission names) |
| 2 | Compare the terminology with the menu | Record the Sell-In/Sell Out/Van Return mismatch against Stock In/Out/Operator Return (O-16) [A-28] |
| 3 | Leave the page without saving | — |

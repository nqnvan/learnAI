# TC-SCOPE-004 — Merchant without inventory enabled is blocked when opening inventory URLs directly
- **Story/AC**: US-14 AC-14-03, AC-14-04; US-12 AC-12-04
- **Type**: Negative / Security
- **Priority**: P1
- **Automation candidate**: Yes
- **Review status**: Approved (lead) — 2026-12-06
- **Author**: qa-test-designer
- **Execution**: Ready — read-only

## Preconditions
Merchant account `pulsemode01` (in `.secrets/uat-credentials.env`), a merchant without Inventory Support enabled.
## Test data
4 URLs: `/CMS/inventory`, `/CMS/inventory/add`, `/CMS/inventory/suppliers`, `/CMS/inventory/sellout/list`.
## Steps
| # | Step | Expected result |
|---|---|---|
| 1 | Log in, view the menu | Inventory has only Item Management |
| 2 | Open each URL | Redirects to `/CMS/noperms?reason=warehouseSupport`, message "Inventory Support is not enabled for your merchant. Please contact your Franchisee to enable it." |
| 3 | Item Management | Only items of its own merchant; M1/M2 `QA-AUTO` items not visible. Warehouse Stock/Stock History columns: record (O-22) |
| 4 | Log out | — |

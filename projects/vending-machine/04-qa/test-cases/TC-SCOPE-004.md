# TC-SCOPE-004 — Merchant chưa bật kho bị chặn khi mở URL kho trực tiếp
- **Story/AC**: US-14 AC-14-03, AC-14-04; US-12 AC-12-04
- **Loại**: Negative / Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc

## Điều kiện tiên quyết
Tài khoản merchant `pulsemode01` (trong `.secrets/uat-credentials.env`), merchant chưa bật Inventory Support.
## Dữ liệu test
4 URL: `/CMS/inventory`, `/CMS/inventory/add`, `/CMS/inventory/suppliers`, `/CMS/inventory/sellout/list`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đăng nhập, xem menu | Inventory chỉ có Item Management |
| 2 | Mở từng URL | Chuyển `/CMS/noperms?reason=warehouseSupport`, thông báo "Inventory Support is not enabled for your merchant. Please contact your Franchisee to enable it." |
| 3 | Item Management | Chỉ item của merchant mình; không thấy item `QA-AUTO` của M1/M2. Cột Warehouse Stock/Stock History: ghi nhận (O-22) |
| 4 | Đăng xuất | — |

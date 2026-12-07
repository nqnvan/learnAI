# TC-PERM-001 — Nhóm quyền WAREHOUSE và ITEM ở Access Level (chỉ xem)
- **Story/AC**: US-13 AC-13-01, AC-13-10
- **Loại**: UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc, **không bấm Save**

## Điều kiện tiên quyết
Admin.
## Dữ liệu test
Một access level bất kỳ.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `/CMS/user/accesslevel/manage` → Edit | Nhóm WAREHOUSE đúng 10 quyền: View Warehouse Receipt, Create Sell-In Receipt, View Inventory Transaction of Item, View Supplier, Create Supplier, Can view Sell Out list, Can create new Sell Out, Manage Van Return Receipts, Approve Sell-Out Receipts, Can manage Stock In/Out Types; có nhóm ITEM (ghi tên quyền) |
| 2 | So thuật ngữ với menu | Ghi lệch Sell-In/Sell Out/Van Return so với Stock In/Out/Operator Return (O-16) [A-28] |
| 3 | Rời trang không lưu | — |

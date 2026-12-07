# TC-SOUT-001 — Form Stock Out Add: trường, Merchant, Type
- **Story/AC**: US-07 AC-07-01, AC-07-02, AC-07-03
- **Loại**: UI / Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Admin.
## Dữ liệu test
M2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `/CMS/inventory/sellout/add` | Có `Merchant *`, Type `*`, Operator `*`, ngày, Description, bảng item, Add Item, Submit (ghi nhận có trường Time không) |
| 2 | Mở Merchant | Chỉ merchant bật Inventory Support (gồm M1, M2); không có merchant đang tắt |
| 3 | Chọn M2, mở Type | `Withdraw`, `Write Off`, type OUT tùy biến, `+ Create new type…`; không có `Purchase In`/`Operator Return` |

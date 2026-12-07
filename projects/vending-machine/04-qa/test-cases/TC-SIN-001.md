# TC-SIN-001 — Form Stock In Add: đủ trường và Merchant chỉ gồm merchant bật kho
- **Story/AC**: US-02 AC-02-01, AC-02-02; US-12 AC-12-04
- **Loại**: UI / Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đăng nhập admin.
## Dữ liệu test
Merchant có kho: `merchant-demo-1`, `merchant-demo-2`. Merchant đối chiếu: chọn 1 merchant ở Merchant List đang tắt Inventory Support (ghi tên; chỉ xem, không bật).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở `/CMS/inventory/add` | Có Merchant, Type `*`, Batch/Invoice No., Date `*`, Time `*`, Supplier (mặc định None), Description, bảng item, Add Item, Submit |
| 2 | Ghi giá trị mặc định Date, Time | Date = hôm nay, Time ≈ giờ hiện tại [A-25] |
| 3 | Mở dropdown Merchant | Có `merchant-demo-1`, `merchant-demo-2`; **không** có merchant đang tắt Inventory Support |
| 4 | Rời form không Submit | Không phiếu mới |

# TC-ITM-001 — Tạo item mới trên merchant có kho: Warehouse Stock = 0, chọn được ở Stock In
- **Story/AC**: US-15 AC-15-01; US-10 AC-10-01; US-03 AC-03-01
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-00b, ST-00d

## Điều kiện tiên quyết
Đăng nhập admin. Chưa có item tên bắt đầu `QA-AUTO` trùng với dataset.
## Dữ liệu test
DS mục 1.2: ITM-C, ITM-A, ITM-S, ITM-X (M2); ITM-C1 (M1). Giá trị Name/SKU/giá/Description đúng như bảng.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `/CMS/machine/items` → thêm ITM-C (M2). Trường bắt buộc khác ngoài DS: điền giá trị tối thiểu và ghi lại | Lưu thành công; ghi nhận SKU `899QA...` có được nhận không (nếu không → dùng SKU dự phòng DS 1.2) |
| 2 | Lọc Merchant M2, tìm `QA-AUTO Coca` | Có ITM-C, giá 1.50, **Warehouse Stock = 0**, không có batch |
| 3 | Tạo tương tự ITM-A (1.20), ITM-S (2.00), ITM-X (0.80) | Cả 3 xuất hiện, Warehouse Stock = 0 mỗi item |
| 4 | Bấm Stock History của ITM-C | Bảng rỗng (0 dòng) |
| 5 | Tạo ITM-C1 ở M1 (cùng tên ITM-C) | Lưu được; Warehouse Stock = 0; M2 vẫn chỉ có 1 item tên này |
| 6 | Stock In Add, Merchant M2, Add Item, tìm `QA-AUTO` | Trả ITM-C, ITM-A, ITM-S, ITM-X; không trả ITM-C1 (không Submit) |

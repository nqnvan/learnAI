# TC-SIN-007 — Nhập bằng type tùy biến, chỉ số lẻ (không thùng) (IN-05)
- **Story/AC**: US-03 AC-03-03; US-02 AC-02-11; US-04 AC-04-10
- **Loại**: Boundary / Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-05

## Điều kiện tiên quyết
TY-IN đã tạo; ITM-A tồn 60.
## Dữ liệu test
DS IN-05: 2026-12-04 09:30, Type TY-IN, Supplier None, No. trống, Desc `QA-AUTO-Nhận điều chuyển từ kho phụ`; ITM-A 0.55, Carton 0, UPC trống, Loose 24, Exp 2027-05-31.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add Item: Carton 0, UPC trống, Loose 24 | Total **24**, Add được (nếu bắt UPC khi Carton = 0 → ghi nhận, nhập UPC 12) |
| 2 | Submit | **Completed** [A-15]; số `SI-yyyyMMdd-nnnn` = số IN-03 kế tiếp nếu cùng ngày tạo |
| 3 | Danh sách Stock In | Type `QA-AUTO Điều chuyển nội bộ`, Supplier trống |
| 4 | Item Management ITM-A | Stock **84**: A1 Rem 60, A2 Rem 24 (cùng Exp 2027-05-31) |
| 5 | Stock History ITM-A | Thêm dòng `QA-AUTO Điều chuyển nội bộ` **+24** |

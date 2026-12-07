# TC-SIN-008 — Carton > 0 nhưng Unit Per Carton trống hoặc 0
- **Story/AC**: US-03 AC-03-04
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Stock In Add, M2, Purchase In; ITM-X. Ghi Warehouse Stock ITM-X = T.
## Dữ liệu test
Carton 2, UPC trống / 0, Loose 0 và Loose 5.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Carton 2, UPC trống, Loose 0, Add | [A-27] Báo lỗi yêu cầu Unit Per Carton; không thêm dòng |
| 2 | Carton 2, UPC 0, Loose 5, Add | Báo lỗi; không được âm thầm tính Total = 5 và bỏ 2 thùng |
| 3 | Nếu dòng nào được thêm: ghi Total hiển thị, **không Submit**, xóa dòng | Warehouse Stock ITM-X = T |

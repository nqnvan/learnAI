# TC-SOUT-026 — Đổi Merchant sau khi thêm item; tìm item gần đúng
- **Story/AC**: US-07 AC-07-10; US-08 AC-08-01
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — không Submit

## Điều kiện tiên quyết
ITM-X có tồn.
## Dữ liệu test
M2, M1; từ khóa `coca 1`, `QA-AUTO`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | M2, Add Item tìm `coca 1` | Chỉ item M2 chứa chuỗi (tìm gần đúng, O-20 theo thiết kế) |
| 2 | Thêm ITM-X 1, đổi Merchant sang M1 | [A-28] Xác nhận rồi xóa Type, Operator, bảng item; không giữ item M2 |
| 3 | M1, tìm `QA-AUTO` | Chỉ ITM-C1 và item M1; không có item M2 |

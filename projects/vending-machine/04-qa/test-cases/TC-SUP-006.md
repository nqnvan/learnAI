# TC-SUP-006 — Update Supplier: Merchant bị khóa, sửa Code/Name, bật/tắt Active
- **Story/AC**: US-01 AC-01-07, AC-01-08; US-02 AC-02-15
- **Loại**: Positive / Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy sau TC-ITM-001 vì cần ITM-X)

## Điều kiện tiên quyết
ITM-X tồn tại ở M2.
## Dữ liệu test
SUP-T: Code `QA-AUTO-SUP-TMP01`, Name `QA-AUTO Supplier tạm`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add SUP-T (M2) | Status Active |
| 2 | Tạo Purchase In M2, Supplier SUP-T, Desc `QA-AUTO-Phiếu giữ tên supplier`, ITM-X Loose 1; Submit | Completed; Warehouse Stock ITM-X tăng đúng +1 |
| 3 | Edit SUP-T | Dialog Update: Merchant bị khóa (không đổi được), Code `*`, Name `*`, toggle Active; không có nút xóa |
| 4 | Xóa trắng Name rồi lưu | Không lưu, lỗi bắt buộc |
| 5 | Đổi Name = `QA-AUTO Supplier tạm (đổi tên)`, lưu | Danh sách hiện tên mới; phiếu ở bước 2 và Stock History ITM-X hiện tên hiện hành (ghi nhận nếu giữ tên cũ) |
| 6 | Tắt Active, lưu | Status Inactive |
| 7 | Stock In Add (M2) mở Supplier | Không còn SUP-T [đề xuất, chờ Q-26] |
| 8 | Danh sách Stock In: mở bộ lọc Supplier; xem phiếu bước 2 | Phiếu cũ vẫn hiện tên supplier; ghi nhận bộ lọc có chọn được supplier Inactive không (đề xuất: có) |
| 9 | Bật lại Active | Supplier xuất hiện lại trong dropdown |

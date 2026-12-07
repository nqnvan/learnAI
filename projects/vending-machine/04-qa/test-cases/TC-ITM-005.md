# TC-ITM-005 — Xóa item tồn 0: khi đang có phiếu Pending và khi chỉ còn lịch sử
- **Story/AC**: US-15 AC-15-05, AC-15-06
- **Loại**: Negative / Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Không (phụ thuộc quy tắc chờ Q-18)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đã tạo ITM-D (DS 1.2) tồn 0.
## Dữ liệu test
Phiếu RET M2, Date hôm nay, Desc `QA-AUTO-Pending giữ item xóa thử`, ITM-D Loose 3.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo RET trên (Pending), ghi số phiếu | Pending; Warehouse Stock ITM-D = 0 [A-16] |
| 2 | Delete ITM-D, xác nhận | [A-18, chờ Q-18] Bị chặn do có phiếu Pending. Nếu xóa được: thử Approve phiếu và ghi kết quả (không được lỗi 500, không tạo tồn "mồ côi"); dừng TC |
| 3 | Cancel phiếu RET | Cancelled; tồn 0 |
| 4 | Delete ITM-D lần nữa | Xóa được (hoặc xóa mềm) |
| 5 | Item Management và Add Item (M2) tìm `QA-AUTO Item xóa thử` | Không còn |
| 6 | Mở Stock In list, tìm số phiếu bước 1 | Phiếu Cancelled vẫn hiển thị tên item [A-18] |

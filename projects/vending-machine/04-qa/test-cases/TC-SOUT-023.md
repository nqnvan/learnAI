# TC-SOUT-023 — Danh sách Stock Out: bộ lọc, phân trang, chi tiết
- **Story/AC**: US-09 AC-09-01, AC-09-02, AC-09-03
- **Loại**: Positive / UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau CP3)

## Điều kiện tiên quyết
OUT-01..OUT-09 đã xử lý.
## Dữ liệu test
M2; ITM-S, ITM-C.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Stock Out | Cột ngày, merchant, type, operator, items, status, action; 10 dòng/trang (O-18) |
| 2 | Lọc M2 + Item ITM-S + Status Completed | **4** phiếu: OUT-04, 05, 08, 09 |
| 3 | Item ITM-C + Status Cancelled | Chỉ OUT-02 (+ phiếu hủy của TC negative nếu lỡ tạo) |
| 4 | Item ITM-C + Type Write Off | Chỉ OUT-03 |
| 5 | Số phiếu không tồn tại `SO-00000000-0000` | Trạng thái rỗng |
| 6 | Chi tiết OUT-05 | ITM-S, batch `QA-AUTO-INV-L001` Exp 2026-12-04, Qty 100, Operator demo01, Performed By; ghi nhận người/giờ Approve [A-15] |

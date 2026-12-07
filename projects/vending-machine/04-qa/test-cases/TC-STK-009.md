# TC-STK-009 — Nhãn Expired / Expiring soon trên Warehouse Stock
- **Story/AC**: US-10 AC-10-05
- **Loại**: UI / Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau CP1, trước ST-19)

## Điều kiện tiên quyết
CP1; ngày chạy 2026-12-06.
## Dữ liệu test
Sn-a (2026-12-04), C2 (2026-12-13, đúng 7 ngày), C1 (2027-06-30).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | ITM-S Warehouse Stock | Tổng **162** gồm cả lô hết hạn; nhãn Expired ở Sn-a: chờ Q-11 |
| 2 | ITM-C | Nhãn "Expiring soon" ở C2: chờ Q-11 (đề xuất ≤ 7 ngày, tính cả ngày thứ 7); C1 không nhãn |
| 3 | Ghi nhận định dạng ngày hạn dùng | Đúng ngày đã nhập, không lệch 1 ngày do múi giờ (pass/fail ngay) |

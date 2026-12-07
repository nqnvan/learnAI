# TC-STK-006 — Stock History: cột, dấu Quantity, Date, Supplier, Performed By, Collected By
- **Story/AC**: US-11 AC-11-01, AC-11-03, AC-11-04, AC-11-05
- **Loại**: Positive / UI
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau CP3)

## Điều kiện tiên quyết
Chuỗi xong.
## Dữ liệu test
ITM-S, ITM-C.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở Stock History ITM-S | Đủ 7 cột; mọi dòng thuộc ITM-S |
| 2 | Quantity | [A-25, chờ Q-25] Nhập dương, xuất âm hoặc có chỉ dấu rõ ràng. Nếu cả hai đều số dương không chiều → ghi bug UI |
| 3 | Date của 2 dòng nhập | [A-25] = 2026-11-30 10:00; ghi nếu là giờ tạo thực |
| 4 | Sắp xếp | [A-25] Date giảm dần |
| 5 | Supplier | Dòng Purchase In = SUP-N; dòng xuất trống |
| 6 | Collected By | 4 dòng xuất (30, 100, 5, 2) = demo01 [A-25]; dòng nhập trống |
| 7 | Performed By | Mọi dòng = user admin đang dùng [A-15] |
| 8 | ITM-C, dòng IN-01 | Receipt # `QA-AUTO-INV-C001`, Supplier `coca cola`, không có dòng của M1 (+48) |

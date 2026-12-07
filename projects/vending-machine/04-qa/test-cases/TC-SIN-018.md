# TC-SIN-018 — Bấm Submit hai lần chỉ tạo một phiếu nhập
- **Story/AC**: US-02 AC-02-16
- **Loại**: Negative (idempotency)
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X; tồn = T. Có thể bật Network throttling "Slow 3G" trong DevTools.
## Dữ liệu test
Purchase In M2, No. trống, Desc `QA-AUTO-double submit`, ITM-X Loose 3.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Double-click Submit | Nút khóa sau lần bấm đầu hoặc chỉ 1 request thành công |
| 2 | Lọc danh sách theo M2, tìm Desc/giờ vừa tạo | Đúng **1** phiếu |
| 3 | Tồn ITM-X | T + **3** (không phải +6) |

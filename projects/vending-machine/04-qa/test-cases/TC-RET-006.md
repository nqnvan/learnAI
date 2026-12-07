# TC-RET-006 — Approve phiếu RET hai lần liên tiếp chỉ cộng tồn một lần
- **Story/AC**: US-06 AC-06-06
- **Loại**: Negative (idempotency)
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X; tồn = T.
## Dữ liệu test
RET M2, Desc `QA-AUTO-double approve RET`, ITM-X Loose 5, W 0.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo phiếu | Pending; ITM-X = T |
| 2 | Mở danh sách ở 2 tab | Cả hai thấy Pending |
| 3 | Approve (double-click nút xác nhận) ở tab 1, ngay sau đó Approve ở tab 2 | Chỉ 1 lần thành công; lần sau báo lỗi hoặc bị bỏ qua |
| 4 | ITM-X và Stock History | Tồn = T + **5** (không phải +10); chỉ một bộ dòng ledger cho phiếu này |

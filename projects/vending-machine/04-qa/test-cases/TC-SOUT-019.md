# TC-SOUT-019 — Không duyệt được hai lần: double-click / hai tab (OUT-08)
- **Story/AC**: US-09 AC-09-09
- **Loại**: Negative (idempotency)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-25, ST-26

## Điều kiện tiên quyết
ITM-S 32 (Sn-a 2, Sn-b 30).
## Dữ liệu test
OUT-08: Withdraw, demo01, ITM-S 5 từ Sn-b, Desc `QA-AUTO-Phiếu để thử bấm Approve 2 lần`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo OUT-08 | Pending |
| 2 | Mở danh sách Stock Out ở 2 tab | Cả 2 thấy Pending |
| 3 | Tab 1: Approve, double-click nút xác nhận | Thành công đúng 1 lần |
| 4 | Tab 2 (chưa tải lại): Approve | Báo lỗi trạng thái hoặc không làm gì; không lỗi 500 |
| 5 | Tab 2: bấm Cancel nếu còn nút | Bị từ chối; phiếu vẫn Completed |
| 6 | Item Management, Stock History ITM-S | **27** (Sn-b **25**), đúng **1** dòng Withdraw 5 |

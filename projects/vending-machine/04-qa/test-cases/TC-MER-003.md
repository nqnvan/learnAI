# TC-MER-003 — Tắt Inventory Support khi còn Pending / còn tồn; bật lại
- **Story/AC**: US-12 AC-12-05, AC-12-06, AC-12-07, AC-12-08
- **Loại**: Negative / Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Không (thao tác cấu hình)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06)**

## Điều kiện tiên quyết
Merchant test được phép tắt/bật, có item tồn 10 và 1 phiếu SO Pending.
## Dữ liệu test
Tồn 10; SO Pending 2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tắt cờ khi còn Pending | [A-17] Bị chặn "Merchant has pending stock receipts" |
| 2 | Cancel SO, tắt cờ | Hộp xác nhận nêu tổng tồn 10; Hủy → cờ giữ nguyên; Xác nhận → tắt |
| 3 | Stock In/Out lọc merchant; tạo phiếu mới | Phiếu cũ chỉ đọc hoặc ẩn (ghi nhận); không tạo được mới |
| 4 | Bật lại | Tồn 10, batch, Stock History nguyên vẹn, không nhân đôi |

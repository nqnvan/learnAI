# TC-SOUT-024 — Ngày phiếu xuất tương lai; bấm Submit hai lần
- **Story/AC**: US-07 AC-07-12, AC-07-11
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X tồn T ≥ 3; ghi số phiếu SO M2 = N.
## Dữ liệu test
Withdraw, demo01, ITM-X 1. Desc `QA-AUTO-ngày tương lai`, `QA-AUTO-double submit SO`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Date 2026-12-07, Submit | Chờ Q-25 (đề xuất: lỗi). Nếu tạo được: Cancel |
| 2 | Date hôm nay, double-click Submit | Đúng **1** phiếu mới Pending |
| 3 | Cancel phiếu bước 2 | Cancelled; ITM-X = T |

# TC-SIN-011 — Expiry Date bằng hoặc trước Receipt Date (O-14)
- **Story/AC**: US-03 AC-03-09, AC-03-08, AC-03-10
- **Loại**: Boundary / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X; ghi Warehouse Stock = T.
## Dữ liệu test
Purchase In M2, Receipt Date 2026-12-06, Desc `QA-AUTO-kiểm hạn dùng`, Loose 1. Expiry: 2026-12-05 / 2026-12-06 / 2026-12-07 / trống.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Expiry 2026-12-05, Add, Submit | Chờ Q-12 (đề xuất A-12: lỗi "Expiry date must be after receipt date", không tạo phiếu). Ghi hành vi thật |
| 2 | Expiry 2026-12-06 (= ngày nhập), Add, Submit | Chờ Q-12 (đề xuất: lỗi). O-14 cho thấy hiện được phép |
| 3 | Expiry 2026-12-07, Submit | Tạo Completed; ITM-X +1, batch Exp 2026-12-07 |
| 4 | Expiry trống, Submit | [A-12] Tạo được; batch Exp hiển thị `-`/trống; ITM-X +1 |
| 5 | Đối chiếu tồn ITM-X | = T + số phiếu tạo thành công trong TC này (mỗi phiếu +1) |

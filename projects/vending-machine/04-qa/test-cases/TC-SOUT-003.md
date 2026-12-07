# TC-SOUT-003 — Danh sách Operator theo merchant
- **Story/AC**: US-07 AC-07-05; US-14 AC-14-06
- **Loại**: Positive / Security (phạm vi dữ liệu)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Admin; form Stock Out Add (không Submit).
## Dữ liệu test
M2, M1; OP = `demo01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | M2, mở Operator, chép toàn bộ danh sách | Có `demo01`. Ghi: có `merchant-demo-2`, `— None —`? [A-14, chờ Q-14] |
| 2 | Đối chiếu với Users (chỉ xem) merchant/group của từng user | Không có user của merchant khác ngoài group quản lý M2; không có user bị khóa [A-14] |
| 3 | Đổi M1, mở Operator, chép danh sách | Không có `merchant-demo-2`; ghi OP-M1 vào DS mục 1.1. `demo01` có mặt hay không: ghi nhận, đối chiếu Users |

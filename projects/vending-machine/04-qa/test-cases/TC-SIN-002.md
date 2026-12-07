# TC-SIN-002 — Chọn Type khi chưa chọn Merchant; Type phụ thuộc Merchant
- **Story/AC**: US-02 AC-02-03, AC-02-04
- **Loại**: Negative / Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Admin, mở form Stock In mới (chưa chọn Merchant).
## Dữ liệu test
M2, M1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm trường Type | Toast `Please choose a Merchant first.`; danh sách type không mở |
| 2 | Chọn M2, mở Type | `Purchase In`, `Operator Return`, type tùy biến M2, `+ Create new type…` |
| 3 | Chọn một type tùy biến M2, đổi Merchant sang M1 | Type bị xóa hoặc không giữ type của M2 |
| 4 | Mở Type với M1 | Không có type tùy biến của M2 |

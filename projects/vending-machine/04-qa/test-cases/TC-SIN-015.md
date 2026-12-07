# TC-SIN-015 — Merchant bắt buộc trên Stock In (O-02, O-17)
- **Story/AC**: US-02 AC-02-05
- **Loại**: Negative / UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Form Stock In mới.
## Dữ liệu test
Desc `QA-AUTO-thiếu merchant`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Quan sát nhãn Merchant | [A-28] Có `*` (hiện không có — O-02; Stock Out có `Merchant *`) |
| 2 | Không chọn Merchant, Submit | Báo lỗi rõ tại Merchant; không tạo phiếu; không lỗi 500 |

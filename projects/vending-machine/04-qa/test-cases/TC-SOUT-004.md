# TC-SOUT-004 — Submit phiếu xuất không có item
- **Story/AC**: US-07 AC-07-06
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Ghi số phiếu SO M2 = N.
## Dữ liệu test
M2, Withdraw, Operator demo01, Desc `QA-AUTO-SO không item`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Submit khi bảng item rỗng | Thông báo yêu cầu ít nhất 1 item (`Please add at least 1 item to submit.` [A-27]); không tạo |
| 2 | Đếm phiếu SO M2 | = N |

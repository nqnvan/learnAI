# TC-PERM-004 — Không có quyền duyệt phiếu RET / Stock Out
- **Story/AC**: US-06 AC-06-08; US-09 AC-09-12; US-13 AC-13-07
- **Loại**: Security / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06, Q-21)**

## Điều kiện tiên quyết
User `QA-AUTO-` thiếu Manage Van Return Receipts và Approve Sell-Out Receipts; có 1 RET và 1 SO Pending.
## Dữ liệu test
RET/SO Pending trên item sandbox.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem phiếu Pending | Không nút Approve/Cancel (quyền Cancel: chờ Q-21) |
| 2 | Gọi API approve | Bị từ chối; tồn không đổi |

# TC-PERM-006 — Thu hồi quyền khi user đang đăng nhập
- **Story/AC**: US-13 AC-13-09
- **Loại**: Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Không
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06, Q-21)**

## Điều kiện tiên quyết
User `QA-AUTO-` đang đăng nhập có quyền Create Sell-In Receipt.
## Dữ liệu test
Phiếu nhập item sandbox Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở form; admin thu hồi quyền ở tab khác | — |
| 2 | Submit | Chờ Q-21 (đề xuất: server từ chối) |

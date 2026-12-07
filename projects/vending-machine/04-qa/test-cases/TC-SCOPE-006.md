# TC-SCOPE-006 — Tài khoản merchant-demo-2: chỉ thấy dữ liệu của mình
- **Story/AC**: US-14 AC-14-03, AC-14-05, AC-14-06; US-05 AC-05-11; US-11 AC-11-11
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06, Q-08)** — chưa có thông tin đăng nhập merchant-demo-2

## Điều kiện tiên quyết
Tài khoản merchant của M2 (cần cấp).
## Dữ liệu test
Dữ liệu DS của M1, M2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In/Out, Suppliers, Item Management | Chờ Q-22 (đề xuất: chỉ M2; không thấy phiếu/supplier M1) |
| 2 | Bộ lọc Merchant/Group | Chờ Q-22 (đề xuất: khóa/ẩn) |
| 3 | URL chi tiết phiếu / Stock History của M1 | Chờ Q-22 (đề xuất: từ chối, không lộ dữ liệu) |

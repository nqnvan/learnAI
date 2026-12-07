# TC-SCOPE-005 — Group chứa merchant bật kho: phạm vi xem và tạo dữ liệu
- **Story/AC**: US-14 AC-14-02, AC-14-04, AC-14-05, AC-14-06, AC-14-07
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06, Q-08)** — chưa có tài khoản group gắn merchant bật kho; chưa được tạo/sửa User

## Điều kiện tiên quyết
Tài khoản group G chứa M2 (cần cấp).
## Dữ liệu test
M2 (trong G), merchant ngoài G.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở các màn kho, dropdown, bộ lọc | Chờ Q-22 (đề xuất: chỉ merchant thuộc G) |
| 2 | Mở URL chi tiết phiếu / Stock History của merchant ngoài G | Chờ Q-22 (đề xuất: 403/404) |
| 3 | Tạo phiếu/supplier/type cho merchant ngoài G | Chờ Q-22 (đề xuất: bị từ chối) |
| 4 | Supplier, type: theo merchant hay chung group | Chờ Q-22/Q-26 |

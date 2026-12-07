# TC-PERM-003 — Không có quyền Create Supplier / Manage Types
- **Story/AC**: US-01 AC-01-10; US-04 AC-04-08; US-13 AC-13-06
- **Loại**: Security / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06, Q-21)**

## Điều kiện tiên quyết
User `QA-AUTO-` thiếu Create Supplier và Can manage Stock In/Out Types.
## Dữ liệu test
Supplier `QA-AUTO-SUP-PERM`; type `QA-AUTO perm type`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Suppliers | Không nút Add; tạo qua API bị từ chối |
| 2 | Edit Supplier / toggle Active | Chờ Q-21 (O-19) |
| 3 | Dropdown Type | Không có `+ Create new type…`; API bị từ chối |

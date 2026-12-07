# TC-MER-002 — Bật Inventory Support và giá trị mặc định khi Add Merchant
- **Story/AC**: US-12 AC-12-02, AC-12-03
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06)**

## Điều kiện tiên quyết
Được phép tạo merchant `QA-AUTO` và bật cờ.
## Dữ liệu test
Merchant mới `QA-AUTO Merchant kho`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add Merchant, quan sát Inventory Support | [A-17] Mặc định tắt |
| 2 | Lưu; mở lookup Stock In | Không có merchant này |
| 3 | Bật cờ, lưu; mở lookup Stock In/Out, Item Management | Có merchant; item hiện Warehouse Stock 0 |

# TC-MER-001 — Cột/toggle Inventory Support khớp lookup Stock In/Out (chỉ xem)
- **Story/AC**: US-12 AC-12-01, AC-12-04
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc. **Không bấm toggle**

## Điều kiện tiên quyết
Admin.
## Dữ liệu test
M1, M2, 2 merchant đang tắt.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `/CMS/merchant/list` | Có cột/toggle Inventory Support; M1, M2 đang bật |
| 2 | Stock In Add và Stock Out Add, mở Merchant | Có M1, M2; không có 2 merchant đang tắt |
| 3 | Đếm số merchant đang bật ở list với số trong dropdown | Bằng nhau |

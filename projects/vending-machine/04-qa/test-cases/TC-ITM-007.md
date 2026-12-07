# TC-ITM-007 — Hồi quy lọc, tìm, sắp xếp, phân trang Item Management
- **Story/AC**: US-15 AC-15-09
- **Loại**: UI (hồi quy)
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-C, ITM-A, ITM-S, ITM-X đã tạo.
## Dữ liệu test
Merchant M2; từ khóa `QA-AUTO`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lọc Merchant M2, tên `QA-AUTO` | Chỉ item QA-AUTO của M2; tổng số khớp số dòng |
| 2 | Sắp xếp theo từng cột có hỗ trợ | Thứ tự đúng; cột Warehouse Stock vẫn gắn đúng item sau sắp xếp |
| 3 | Chuyển trang, đổi số dòng/trang (bỏ lọc tên) | Không lặp/mất dòng, tổng không đổi, không lỗi |

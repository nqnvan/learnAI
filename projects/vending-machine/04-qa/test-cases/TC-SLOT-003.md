# TC-SLOT-003 — Smoke Analytic Transactions, Machine list, Machine Models, Validator Program
- **Story/AC**: US-16 AC-16-05, AC-16-07, AC-16-08, AC-16-09; US-15 AC-15-11
- **Loại**: UI (smoke)
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc

## Điều kiện tiên quyết
Admin.
## Dữ liệu test
M2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `/CMS/analytic/transaction`, lọc theo item của M2 | Tải được, không lỗi |
| 2 | `/CMS/machine/list`, `/CMS/machine/model/list` | Tải được; trạng thái tồn slot hiển thị, Total Slot hiển thị |
| 3 | Validator Program: mở chọn item (không lưu) | Danh sách item tải được |
| 4 | Ghi nhận có cảnh báo tồn kho/hết hạn mức kho không | Ngoài phạm vi (A-29), chỉ ghi nhận |

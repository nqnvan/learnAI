# TC-SLOT-002 — Sửa slot, Reset All Sold Count, Notification Setting khi có kho
- **Story/AC**: US-16 AC-16-01, AC-16-03, AC-16-04, AC-16-06
- **Loại**: Positive (hồi quy)
- **Ưu tiên**: P1
- **Ứng viên automation**: Không (cấu hình)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06)**

## Điều kiện tiên quyết
Được phép sửa slot/Notification trên máy test của M2.
## Dữ liệu test
Item `QA-AUTO` gán slot.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Sửa Item, Capacity 10, Alert Level 3, lưu | Lưu đúng; Warehouse Stock không đổi |
| 2 | Reset All Sold Count | Sold Quantity = 0; Warehouse Stock, batch, History không đổi [A-19] |
| 3 | Giao dịch bán thử (cần thiết bị) | Không có dòng "sale" ở Stock History [A-19] |
| 4 | Lưu cấu hình cảnh báo slot thấp | Lưu và hoạt động như trước |

## Ghi chú
Phủ cả AC-15-10/AC-15-11 (xóa item đang gán slot/Validator Program) khi được phép.

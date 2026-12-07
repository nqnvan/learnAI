# TC-RET-001 — Tạo phiếu Operator Return: Pending, chưa tác động tồn (RT-01, RT-02)
- **Story/AC**: US-06 AC-06-01, AC-06-02
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có (sau khi chốt Q-10)
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-11, ST-12

## Điều kiện tiên quyết
CP sau ST-10: ITM-C = 282 (C1 246, C2 36); Stock History ITM-C 3 dòng (nếu ledger không ghi phiếu Cancelled).
## Dữ liệu test
DS mục 3: RT-01 (R 20, W 5, Exp 2026-12-13, 2026-12-05 16:00), RT-02 (R 10, 16:30).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In Add, M2, Type `Operator Return` | **Ghi lại đầy đủ các trường** của form và hộp Add Item (có Supplier? Operator? Write Off Quantity? batch gốc?) — ảnh chụp |
| 2 | Nhập RT-01, Submit | Số `RET-yyyyMMdd-nnnn`, Status **Pending**, có nút Approve / Cancel |
| 3 | Item Management ITM-C | Stock **282**, không có batch RET [A-16] |
| 4 | Stock History ITM-C | Không thêm dòng — chờ Q-10c (ghi số dòng và nội dung thật) |
| 5 | Tạo RT-02, Submit | Pending; số RET khác RT-01 |
| 6 | Xem lại tồn ITM-C | **282** |

## Ghi chú
Nếu form không có Write Off: tạo RT-01 với Loose 20, dùng cột "nếu W=0" của DS mục 5 từ ST-14.

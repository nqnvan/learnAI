# TC-SIN-006 — Nhập lô thứ 2 cùng item, hạn gần hơn (≤ 7 ngày) (IN-04)
- **Story/AC**: US-03 AC-03-13, AC-03-10; US-10 AC-10-01, AC-10-03
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-04

## Điều kiện tiên quyết
ITM-C tồn 246 (ST-01).
## Dữ liệu test
DS IN-04: 2026-12-03 14:00, `coca cola`, No. `QA-AUTO-INV-C002`, Desc `QA-AUTO-Nhập Coca lô 2 hạn gần`; ITM-C 0.88, Carton 4, UPC 24, Loose 0, Exp 2026-12-13.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm item | Total **96** |
| 2 | Submit | Completed |
| 3 | Item Management ITM-C | Warehouse Stock **342**; batch C1 `...C001` Rem **246** (2027-06-30), C2 `...C002` Rem **96** (2026-12-13) |
| 4 | Stock History ITM-C | 2 dòng: +246, +96; Σ = 342 |

# TC-SIN-023 — Lọc khoảng Receipt Date (đầu mút, From > To)
- **Story/AC**: US-05 AC-05-03
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau ST-05)

## Điều kiện tiên quyết
IN-01..IN-05 đã tạo đúng ngày lùi.
## Dữ liệu test
M2, Batch No./Item dùng để loại dữ liệu cũ: Item ITM-C.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Item ITM-C, From = To = 2026-11-30 | Chỉ IN-01 |
| 2 | From 2026-11-30, To 2026-12-03 | IN-01, IN-04 (bao gồm 2 đầu mút) [A-25] |
| 3 | From 2026-12-04, To 2026-12-01 | Báo lỗi khoảng ngày/không cho chọn, hoặc rỗng; không lỗi 500 |

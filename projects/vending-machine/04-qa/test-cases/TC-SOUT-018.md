# TC-SOUT-018 — Stock Out bằng type tùy biến và Approve (OUT-07)
- **Story/AC**: US-09 AC-09-07; US-04 AC-04-10
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-23, ST-24

## Điều kiện tiên quyết
ITM-A 24 (A2 24); TY-OUT đã tạo.
## Dữ liệu test
OUT-07: TY-OUT, demo01, ITM-A 6 từ A2, Desc `QA-AUTO-Chuyển sang kho phụ`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo OUT-07 | **Pending** [A-15]; ITM-A 24 |
| 2 | Approve | Completed |
| 3 | Item Management ITM-A | **18** (A2 18) |
| 4 | Stock History ITM-A | `QA-AUTO Điều chuyển nội bộ` **6** (âm), Collected By demo01 |

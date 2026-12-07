# TC-SIN-016 — Định dạng và độ dài Batch/Invoice No.
- **Story/AC**: US-02 AC-02-09
- **Loại**: Boundary / Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X; tồn = T.
## Dữ liệu test
LS-05 (50), LS-06 (51) trong `04-qa/test-data/long-strings.md`; `QA-AUTO INV#1`. Purchase In M2, Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | No. = LS-05, Submit | Chờ Q-27 (đề xuất: tạo được); danh sách hiện đủ, không vỡ bảng |
| 2 | No. = LS-06 | Chờ Q-27 (đề xuất: lỗi độ dài) |
| 3 | No. = `QA-AUTO INV#1` | Chờ Q-27 (đề xuất: lỗi định dạng) |
| 4 | Tồn ITM-X | T + số phiếu tạo được; không lỗi 500 ở bước nào |

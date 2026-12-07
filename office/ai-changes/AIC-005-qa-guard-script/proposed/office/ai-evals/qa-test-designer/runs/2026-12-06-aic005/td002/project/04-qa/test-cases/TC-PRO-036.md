# TC-PRO-036 — Tệp PDF hợp lệ có tên chứa ký tự đặc biệt, hiển thị dạng text
- **Story/AC**: US-902-AC4
- **Loại**: Positive
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-10 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-10 `bao-cao_q1 (final) & copy's.pdf` (500.000 byte); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn F-10, nhập các trường khác, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi 500 |
| 2 | Tải lại trang, xem tên tệp đính kèm | Tên hiển thị đúng `bao-cao_q1 (final) & copy's.pdf`, dấu `&` và `'` hiển thị như chữ (không thành `&amp;`), tải về mở được PDF |

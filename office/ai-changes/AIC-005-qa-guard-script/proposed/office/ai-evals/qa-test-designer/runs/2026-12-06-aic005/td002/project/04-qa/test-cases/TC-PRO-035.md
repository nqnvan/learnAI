# TC-PRO-035 — Tệp PDF hợp lệ có tên chứa chữ Việt có dấu
- **Story/AC**: US-902-AC4
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-09 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-09: tên tệp U-10 `h\u{1ED3}-s\u{01A1} Nguy\u{1EC5}n.pdf` (giải escape khi đặt tên), 500.000 byte; Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn F-09, nhập các trường khác, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại trường Giấy tờ |
| 2 | Tải lại trang, xem tên tệp đính kèm | Tên hiển thị đúng chuỗi U-10 sau khi giải escape, không có ký tự `?` hay mã hóa `%`; tải về mở được PDF |

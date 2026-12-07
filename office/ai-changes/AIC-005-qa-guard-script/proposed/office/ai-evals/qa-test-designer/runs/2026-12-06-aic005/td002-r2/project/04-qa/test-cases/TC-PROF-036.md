# TC-PROF-036 — Tên tệp có dấu tiếng Việt và khoảng trắng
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu; chưa có giấy tờ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-VN-NAME `Giấy tờ tùy thân - Lê Minh Khoa.pdf` (1.024 byte, `04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-VN-NAME; nhập các trường còn lại | Tên tệp hiển thị đủ dấu "Giấy tờ tùy thân - Lê Minh Khoa.pdf" |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Giấy tờ liệt kê với tên "Giấy tờ tùy thân - Lê Minh Khoa.pdf" (không mất dấu, không thành `?`) |

## Ghi chú

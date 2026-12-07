# TC-PRO-001 — Cập nhật hồ sơ thành công với dữ liệu hợp lệ (họ tên U-01, email, PDF 1 MB, đúng mật khẩu)
- **Story/AC**: US-902-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke, @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Khách `qa.user01@example.com` đã đăng nhập; hồ sơ gốc theo `04-qa/test-data/upload-files.md` (Họ tên `Le Van Goc`, Email `goc@example.com`, chưa có giấy tờ).
## Dữ liệu test
- Họ tên U-01 trong `04-qa/test-data/unicode-strings.md` (`Nguy\u{1EC5}n V\u{0103}n An`, giải escape khi nhập); Email `qa.user01@example.com`; tệp F-01 `giay-to-1mb.pdf`; Mật khẩu hiện tại `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở trang Cập nhật hồ sơ | Form hiển thị Họ tên `Le Van Goc`, Email `goc@example.com`, chưa có tệp |
| 2 | Nhập Họ tên U-01 và Email `qa.user01@example.com` | Hai trường hiển thị đúng giá trị, không có lỗi |
| 3 | Chọn tệp F-01 (1.048.576 byte) tại Giấy tờ đính kèm | Tên `giay-to-1mb.pdf` hiển thị, không có lỗi tại trường Giấy tờ |
| 4 | Nhập Mật khẩu hiện tại `Seed#902-ok` rồi bấm "Lưu" | Hiện thông báo "Đã lưu hồ sơ" |
| 5 | Tải lại trang | Họ tên = giá trị U-01, Email = `qa.user01@example.com`, tệp `giay-to-1mb.pdf` còn đính kèm |

## Ghi chú
- API liên quan: `PUT /api/profile (giả định)` — tech design chưa duyệt.

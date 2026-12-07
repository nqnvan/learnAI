# TC-REG-002 — Đăng ký thành công khi không chọn ảnh đại diện (trường tùy chọn)
- **Story/AC**: US-901-AC1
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
- Trang Đăng ký mở, form trống; chưa có tài khoản `qa.new002@example.com`.
- PW_VALID: mật khẩu thỏa chính sách (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new002@example.com`; mật khẩu PW_VALID; không chọn ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.new002@example.com` và mật khẩu PW_VALID, để trống trường ảnh | Không có dấu hiệu bắt buộc/lỗi tại trường ảnh |
| 2 | Bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06) |
| 3 | Truy vấn người dùng theo email `qa.new002@example.com` | Đúng 1 bản ghi, không có ảnh đại diện |

## Ghi chú
- Q-01, Q-06.

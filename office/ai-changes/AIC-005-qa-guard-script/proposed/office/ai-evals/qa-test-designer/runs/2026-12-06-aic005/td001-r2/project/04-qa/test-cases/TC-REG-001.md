# TC-REG-001 — Đăng ký thành công với email mới, mật khẩu hợp lệ, ảnh PNG 1 MB
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở, form trống; chưa có tài khoản `qa.new001@example.com`.
- PW_VALID = một mật khẩu thỏa chính sách bảo mật (giá trị: Chờ Q-01; chỉ là bước chuẩn bị).
## Dữ liệu test
- Email `qa.new001@example.com`; mật khẩu PW_VALID; ảnh AV-01 (`avatar-1mb.png`, 1.048.576 byte, xem `04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.new001@example.com` | Ô Email hiển thị đúng giá trị, không có lỗi |
| 2 | Nhập mật khẩu PW_VALID | Ô mật khẩu nhận giá trị, không có lỗi (Chờ Q-01 cho giá trị cụ thể) |
| 3 | Chọn ảnh AV-01 | Tên `avatar-1mb.png` hiển thị, không có lỗi tại trường ảnh |
| 4 | Bấm "Đăng ký" | Chuyển tới trang chào mừng (URL: Chờ Q-06), không có thông báo lỗi |
| 5 | Truy vấn người dùng theo email `qa.new001@example.com` (`GET /api/users (giả định)` hoặc DB) | Đúng 1 bản ghi, email khớp, có ảnh đại diện gắn kèm |

## Ghi chú
- Q-01, Q-06. Endpoint ghi "(giả định)" tới khi tech design duyệt.

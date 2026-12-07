# TC-REG-012 — Sau lỗi ảnh, đổi sang ảnh hợp lệ thì đăng ký thành công
- **Story/AC**: US-901-AC3
- **Loại**: UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new012@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new012@example.com`; ảnh sai AV-05 (`avatar-anim.gif`), ảnh đúng AV-11 (`avatar-small.jpg`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-05, bấm "Đăng ký" | Hiện lỗi tại trường ảnh; không tạo tài khoản; email và mật khẩu đã nhập vẫn còn trong form (Chờ Q-03 nếu BA quy định xóa) |
| 2 | Chọn lại AV-11 | Lỗi tại trường ảnh biến mất; tên `avatar-small.jpg` hiển thị |
| 3 | Bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06); đúng 1 bản ghi cho `qa.new012@example.com` |

## Ghi chú
- Q-01, Q-03, Q-06.

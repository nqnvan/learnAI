# TC-REG-002 — Email đúng 100 ký tự được chấp nhận (biên tối đa)
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email E-MAX chưa có tài khoản.
## Dữ liệu test
- Email E-MAX (100 ký tự, `04-qa/test-data/email-strings.md`); mật khẩu hợp lệ: Chờ Q-01; không chọn ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập E-MAX vào Email (xác minh `len` = 100 trước) | Ô nhận đủ 100 ký tự, không bị cắt, không lỗi |
| 2 | Nhập mật khẩu hợp lệ | Chờ Q-01 (không tính pass/fail) |
| 3 | Bấm "Đăng ký" | Tài khoản tạo thành công, chuyển tới trang chào mừng; email lưu đủ 100 ký tự |

## Ghi chú
Blocked bởi Q-01.

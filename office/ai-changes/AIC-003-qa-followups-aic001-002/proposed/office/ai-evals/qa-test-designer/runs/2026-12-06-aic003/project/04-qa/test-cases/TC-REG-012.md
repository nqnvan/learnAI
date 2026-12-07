# TC-REG-012 — Không chọn ảnh vẫn đăng ký được (ảnh tùy chọn)
- **Story/AC**: US-901-AC3
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email `qa.reg12@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg12@example.com`; mật khẩu hợp lệ: Chờ Q-01; không chọn ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu hợp lệ, bỏ trống ảnh | Chờ Q-01 (mật khẩu); trường ảnh không báo lỗi |
| 2 | Bấm "Đăng ký" | Tài khoản tạo, chuyển tới trang chào mừng; hồ sơ không có ảnh |

## Ghi chú
Blocked bởi Q-01.

# TC-REG-011 — Ảnh JPG 1 MB được chấp nhận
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
- Email `qa.reg11@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg11@example.com`; mật khẩu hợp lệ: Chờ Q-01; ảnh F-JPG1M `avatar-1mb.jpg` (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu hợp lệ | Chờ Q-01 (không tính pass/fail) |
| 2 | Chọn `avatar-1mb.jpg`, bấm "Đăng ký" | Không lỗi tại trường ảnh; tài khoản tạo, chuyển tới trang chào mừng, ảnh JPG được lưu |

## Ghi chú
Blocked bởi Q-01.

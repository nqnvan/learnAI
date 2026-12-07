# TC-REG-010 — Ảnh PNG đúng 2 MB (2.097.152 byte) được chấp nhận
- **Story/AC**: US-901-AC3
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
- Email `qa.reg10@example.com` chưa có tài khoản. File F-PNG2M đã sinh và kiểm đúng 2.097.152 byte.
## Dữ liệu test
- Email `qa.reg10@example.com`; mật khẩu hợp lệ: Chờ Q-01; ảnh F-PNG2M `avatar-2mb-exact.png` (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu hợp lệ | Chờ Q-01 (không tính pass/fail) |
| 2 | Chọn `avatar-2mb-exact.png` | Không có lỗi tại trường ảnh (biên 2 MiB chấp nhận; chờ Q-04 về định nghĩa MB) |
| 3 | Bấm "Đăng ký" | Tài khoản tạo thành công, chuyển tới trang chào mừng, ảnh được lưu |

## Ghi chú
Blocked bởi Q-01; định nghĩa "2 MB" chờ Q-04 (giả định 2 MiB).

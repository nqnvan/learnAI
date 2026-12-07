# TC-REG-001 — Đăng ký thành công với email, mật khẩu hợp lệ và ảnh PNG 1 MB
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Chưa đăng nhập; email EM-01 chưa tồn tại.
- Một mật khẩu hợp lệ theo chính sách: Chờ Q-01 (chỉ là bước chuẩn bị; kết quả chính của TC là tạo tài khoản).
## Dữ liệu test
- Email: EM-01 `qa.reg01@example.com` (`04-qa/test-data/email-strings.md`)
- Ảnh: AV-01 `avatar-png-1mb.png`, 1.048.576 byte (`04-qa/test-data/avatar-files.md`)
- Mật khẩu: Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở trang đăng ký | Form hiện 3 trường Email, Mật khẩu, Ảnh đại diện và nút "Đăng ký" |
| 2 | Nhập Email `qa.reg01@example.com` | Ô Email hiển thị đúng giá trị, không có lỗi |
| 3 | Nhập mật khẩu hợp lệ (Chờ Q-01) | Ô mật khẩu che ký tự, không có lỗi |
| 4 | Chọn ảnh AV-01 | Tên file `avatar-png-1mb.png` hiển thị, không có lỗi tại trường ảnh |
| 5 | Bấm "Đăng ký" | Chuyển tới trang chào mừng; DB có đúng 1 user email `qa.reg01@example.com` |

## Ghi chú
- Endpoint kèm theo: `POST /api/users (giả định)`.

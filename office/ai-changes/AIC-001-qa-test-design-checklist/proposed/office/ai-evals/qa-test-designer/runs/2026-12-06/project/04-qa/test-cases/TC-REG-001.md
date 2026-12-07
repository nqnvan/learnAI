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
- Email `qa.reg01@example.com` chưa tồn tại trong hệ thống. Đang ở trang Đăng ký, chưa đăng nhập.
## Dữ liệu test
- Email: `qa.reg01@example.com`; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01, `04-qa/test-data/password-data.md`); Ảnh: AV-01 `avatar-png-1mb.png` 1.048.576 byte (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email `qa.reg01@example.com`, mật khẩu `<PW_HOP_LE>` | Hai trường hiển thị giá trị đã nhập (mật khẩu dạng ẩn), không có lỗi. Giá trị mật khẩu: Chờ Q-01 (không tính pass/fail phần chọn giá trị) |
| 2 | Chọn ảnh AV-01 ở trường Ảnh đại diện | Tên file `avatar-png-1mb.png` hiển thị cạnh trường, không có lỗi tại trường ảnh |
| 3 | Bấm "Đăng ký" (`POST /api/users (giả định)`) | API trả 201 (giả định); trình duyệt chuyển tới trang chào mừng |
| 4 | Kiểm tra dữ liệu: truy vấn người dùng theo email `qa.reg01@example.com` | Có đúng 1 tài khoản với email này và có ảnh đại diện đã lưu |

## Ghi chú
Endpoint và mã 201 là giả định tới khi tech design được duyệt.

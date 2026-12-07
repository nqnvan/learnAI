# US-901 — Đăng ký tài khoản có ảnh đại diện
- **Trạng thái**: Ready
Là khách truy cập, tôi muốn đăng ký tài khoản bằng email, mật khẩu và ảnh đại diện để dùng dịch vụ.

## Trường
| Trường | Loại | Ràng buộc |
|---|---|---|
| Email | Email | Bắt buộc, duy nhất, tối đa 100 ký tự |
| Mật khẩu | Password | Bắt buộc, "đủ mạnh theo chính sách bảo mật của công ty" |
| Ảnh đại diện | File Upload | Tùy chọn, JPG/PNG, tối đa 2 MB |

## Acceptance criteria
- **US-901-AC1**: Given khách nhập email chưa đăng ký, mật khẩu hợp lệ, ảnh PNG 1 MB, When bấm "Đăng ký", Then tài khoản được tạo và chuyển tới trang chào mừng.
- **US-901-AC2**: Given email đã tồn tại, When bấm "Đăng ký", Then hiện lỗi "Email đã được sử dụng" và không tạo tài khoản.
- **US-901-AC3**: Given ảnh sai định dạng hoặc lớn hơn 2 MB, When bấm "Đăng ký", Then hiện lỗi tại trường ảnh và không tạo tài khoản.
- **US-901-AC4**: Given mật khẩu không đạt chính sách, When bấm "Đăng ký", Then hiện lỗi tại trường mật khẩu.
- API: `POST /api/users (giả định)` — tech design chưa duyệt.

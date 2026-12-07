# TC-REG-001 — Đăng ký thành công với email mới, mật khẩu hợp lệ, ảnh PNG 1 MB
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg01@example.com` chưa có tài khoản. Trang Đăng ký mở (giả định `/register`).
## Dữ liệu test
- Email E-OK `qa.reg01@example.com`; mật khẩu hợp lệ: **Chờ Q-01** (không tự đặt); ảnh F-PNG1M (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg01@example.com` | Ô Email hiển thị đúng giá trị, không có lỗi |
| 2 | Nhập Mật khẩu hợp lệ | Chờ Q-01 (không tính pass/fail); ô hiển thị dạng ẩn |
| 3 | Chọn ảnh `avatar-1mb.png` | Tên file hiển thị ở trường ảnh, không có lỗi tại trường ảnh |
| 4 | Bấm "Đăng ký" | `POST /api/users (giả định)` trả 201 (giả định, Q-06); tài khoản `qa.reg01@example.com` tồn tại đúng 1 bản ghi; chuyển tới trang chào mừng |

## Ghi chú
Blocked bởi Q-01 (cần mật khẩu hợp lệ). Cũng là TC tương phản "email chưa tồn tại" cho AC2 và TC positive cho AC4.

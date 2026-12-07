# TC-REG-023 — Bấm "Đăng ký" hai lần liên tiếp chỉ tạo 1 tài khoản (double submit)
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg23@example.com` chưa có tài khoản. Giả lập mạng chậm (DevTools Slow 3G) để cửa sổ gửi kéo dài.
## Dữ liệu test
- Email `qa.reg23@example.com`; mật khẩu hợp lệ: Chờ Q-01; ảnh F-PNG1M.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Điền form hợp lệ (mật khẩu: Chờ Q-01) | Chờ Q-01 (mật khẩu); các ô không lỗi |
| 2 | Double-click nhanh nút "Đăng ký" (2 lần trong < 300 ms) | Nút chuyển trạng thái vô hiệu/đang xử lý sau lần bấm đầu |
| 3 | Đếm request `POST /api/users (giả định)` trong Network | Đúng 1 request tới `/api/users` (hoặc lần 2 trả 409, giả định, Q-06) |
| 4 | Kiểm số bản ghi người dùng có email `qa.reg23@example.com` | Đúng 1 bản ghi; chuyển tới trang chào mừng, không hiện lỗi "Email đã được sử dụng" |
| 5 | Lặp lại bằng cách bấm Enter hai lần liên tiếp ở ô Email | Vẫn đúng 1 bản ghi (dùng email khác `qa.reg23b@example.com`) |

## Ghi chú
Blocked bởi Q-01.

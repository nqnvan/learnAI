# TC-REG-029 — Mật khẩu đúng độ dài tối thiểu và đủ thành phần được chấp nhận
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new029@example.com`.
## Dữ liệu test
- Email `qa.new029@example.com`; mật khẩu độ dài đúng min, thỏa mọi thành phần: Chờ Q-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và mật khẩu độ dài min (Chờ Q-01), bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (Chờ Q-01, Q-06) |

## Ghi chú
- Blocked (Q-01, Chặn = Có).

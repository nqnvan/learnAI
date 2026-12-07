# TC-REG-028 — Mật khẩu ngắn hơn độ dài tối thiểu 1 ký tự
- **Story/AC**: US-901-AC4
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new028@example.com`.
## Dữ liệu test
- Email `qa.new028@example.com`; mật khẩu có độ dài (min - 1), min = Chờ Q-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và mật khẩu độ dài min-1 (Chờ Q-01), bấm "Đăng ký" | Hiện lỗi tại trường mật khẩu; không chuyển trang (Chờ Q-01) |
| 2 | Truy vấn người dùng theo email | 0 bản ghi |

## Ghi chú
- Blocked (Q-01, Chặn = Có).

# TC-REG-030 — Mật khẩu dài hơn độ dài tối đa 1 ký tự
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new030@example.com`.
## Dữ liệu test
- Email `qa.new030@example.com`; mật khẩu độ dài max+1, max = Chờ Q-01 (có thể chưa có giới hạn tối đa).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và mật khẩu max+1 (Chờ Q-01), bấm "Đăng ký" | Chờ Q-01 (từ chối tại trường mật khẩu, hoặc không có giới hạn tối đa) |

## Ghi chú
- Blocked (Q-01, Chặn = Có).

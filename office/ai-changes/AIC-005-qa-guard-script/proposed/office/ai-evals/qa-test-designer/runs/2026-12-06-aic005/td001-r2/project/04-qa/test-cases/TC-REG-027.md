# TC-REG-027 — Mật khẩu không đạt chính sách bị từ chối tại trường mật khẩu
- **Story/AC**: US-901-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new027@example.com`.
## Dữ liệu test
- Email `qa.new027@example.com`; mật khẩu vi phạm chính sách: Chờ Q-01 (chưa có chính sách, không tự đặt giá trị).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và mật khẩu vi phạm chính sách (Chờ Q-01), bấm "Đăng ký" | Hiện lỗi tại trường mật khẩu; nội dung lỗi Chờ Q-01; không chuyển trang |
| 2 | Truy vấn người dùng theo email `qa.new027@example.com` | 0 bản ghi |

## Ghi chú
- Blocked (Q-01, Chặn = Có). Báo qa-lead. Giữ Draft tới khi chính sách được chốt.

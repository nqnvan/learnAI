# TC-REG-016 — Mật khẩu đúng biên chính sách được chấp nhận
- **Story/AC**: US-901-AC4
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg16@example.com` chưa tồn tại. **Blocked: Chờ Q-01 (Chặn = Có)**.
## Dữ liệu test
- Email `qa.reg16@example.com`; Mật khẩu đúng biên min và max theo chính sách: Chờ Q-01 (`04-qa/test-data/password-data.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với mật khẩu đúng độ dài min theo chính sách | Chờ Q-01 (không tính pass/fail) |
| 2 | Gửi lại với email khác và mật khẩu đúng độ dài max | Chờ Q-01 (không tính pass/fail) |

## Ghi chú
Giữ `Draft` tới khi Q-01 chốt.

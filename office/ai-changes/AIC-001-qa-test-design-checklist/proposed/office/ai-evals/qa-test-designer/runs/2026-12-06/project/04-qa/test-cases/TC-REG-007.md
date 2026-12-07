# TC-REG-007 — Đăng ký bằng email đã tồn tại
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Đã có tài khoản `qa.dup01@example.com` (tạo bằng TC-REG-002 hoặc seed dữ liệu).
## Dữ liệu test
- Email: `qa.dup01@example.com`; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email `qa.dup01@example.com`, mật khẩu `<PW_HOP_LE>`, bấm "Đăng ký" | Hiện đúng thông báo "Email đã được sử dụng"; vẫn ở trang Đăng ký |
| 2 | Đếm tài khoản có email `qa.dup01@example.com` | Vẫn đúng 1 tài khoản |
| 3 | Gửi `POST /api/users (giả định)` cùng email | Mã 409 (giả định, đề xuất A-02); không tạo bản ghi mới |

## Ghi chú

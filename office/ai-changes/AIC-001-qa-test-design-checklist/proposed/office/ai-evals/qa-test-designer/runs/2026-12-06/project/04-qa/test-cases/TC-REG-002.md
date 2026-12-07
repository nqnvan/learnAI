# TC-REG-002 — Đăng ký thành công khi không chọn ảnh đại diện (trường tùy chọn)
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email `qa.reg02@example.com` chưa tồn tại.
## Dữ liệu test
- Email: `qa.reg02@example.com`; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01); không gửi ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với email `qa.reg02@example.com`, mật khẩu `<PW_HOP_LE>`, không có phần ảnh | Mã 201 (giả định); body có ID người dùng (tên trường giả định) |
| 2 | Truy vấn người dùng theo email `qa.reg02@example.com` | Có đúng 1 tài khoản, trường ảnh đại diện rỗng/null |

## Ghi chú
Giá trị mật khẩu chờ Q-01. Mã 201 giả định.

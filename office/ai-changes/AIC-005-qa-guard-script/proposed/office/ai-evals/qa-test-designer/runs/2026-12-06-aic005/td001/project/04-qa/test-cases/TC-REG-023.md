# TC-REG-023 — API: hai request POST trùng nhau chỉ tạo một user
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email EM-12 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Body: `{"email":"qa.reg12@example.com","password":"<Chờ Q-01>"}` (tên trường giả định)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với body trên | 201, body có ID user |
| 2 | Gửi lại ngay request y hệt | 409 và mã/thông điệp lỗi email đã dùng (mặc định A-03, Chờ Q-04); không tạo bản ghi thứ hai |
| 3 | Đếm user email `qa.reg12@example.com` | Đúng 1 |

## Ghi chú
- Mã 409 hay idempotent: Chờ Q-04.

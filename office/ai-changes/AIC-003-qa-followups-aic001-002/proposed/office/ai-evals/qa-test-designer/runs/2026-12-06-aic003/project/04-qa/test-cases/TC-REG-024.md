# TC-REG-024 — Hai request API đồng thời cùng email chỉ tạo 1 tài khoản
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg24@example.com` chưa có tài khoản.
## Dữ liệu test
- Payload `{"email":"qa.reg24@example.com","password":"<Chờ Q-01>"}` (tên trường giả định).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi đồng thời 2 request `POST /api/users (giả định)` cùng payload | Chờ Q-01 (mật khẩu); một request 201, request còn lại 409 (giả định, Q-06), không có 5xx |
| 2 | Đếm bản ghi có email `qa.reg24@example.com` | Đúng 1 bản ghi |

## Ghi chú
Blocked bởi Q-01; mã HTTP chờ tech design (review delta).

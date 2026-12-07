# TC-PRO-047 — Gọi API cập nhật hồ sơ không có token trả 401
- **Story/AC**: US-902-AC1
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Security, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Hồ sơ gốc `qa.user01@example.com`: Họ tên `Le Van Goc`.
## Dữ liệu test
- Body JSON (tên trường giả định): `{"fullName":"Le An","email":"qa.user01@example.com","currentPassword":"Seed#902-ok"}`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `PUT /api/profile (giả định)` không có header Authorization, body như trên | HTTP 401 (mã giả định chờ OpenAPI); không có thay đổi dữ liệu |
| 2 | `PUT /api/profile (giả định)` với token sai `Bearer invalid.token.value` | HTTP 401; body lỗi không lộ thông tin nội bộ |
| 3 | Đăng nhập hợp lệ và mở hồ sơ | Họ tên vẫn `Le Van Goc` |

## Ghi chú
- Mã và tên trường là giả định tới khi tech design/OpenAPI duyệt; khi đó chạy review delta.

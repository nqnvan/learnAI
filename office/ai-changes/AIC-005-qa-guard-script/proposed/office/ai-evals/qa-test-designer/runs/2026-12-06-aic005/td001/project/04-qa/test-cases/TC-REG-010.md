# TC-REG-010 — Email đã tồn tại bị từ chối với lỗi "Email đã được sử dụng"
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
- Đã có user EM-09 `qa.exist01@example.com` (seed). Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-09 `qa.exist01@example.com`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.exist01@example.com`, mật khẩu hợp lệ (Chờ Q-01) | Không có lỗi trước khi gửi |
| 2 | Bấm "Đăng ký" | Hiện đúng thông báo "Email đã được sử dụng"; ở lại trang đăng ký; số user email này vẫn là 1 |

## Ghi chú
- `POST /api/users (giả định)` email trùng → 409 (Chờ Q-04).

# TC-REG-035 — Hai tab đăng ký cùng một email gần như đồng thời
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Chưa có tài khoản `qa.race035@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.race035@example.com`; mật khẩu PW_VALID; không ảnh. Hai request gửi song song tới `POST /api/users (giả định)`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi đồng thời 2 request `POST /api/users (giả định)` cùng email và mật khẩu | Đúng 1 request thành công (201 giả định), request còn lại bị từ chối với 409 (giả định) và thông báo "Email đã được sử dụng"; không có 500 |
| 2 | Đếm bản ghi với `qa.race035@example.com` | Đúng 1 bản ghi |

## Ghi chú
- Mã trạng thái theo Q-06. Cách hai tab trên UI tương đương: bấm gần như đồng thời, kết quả giống.

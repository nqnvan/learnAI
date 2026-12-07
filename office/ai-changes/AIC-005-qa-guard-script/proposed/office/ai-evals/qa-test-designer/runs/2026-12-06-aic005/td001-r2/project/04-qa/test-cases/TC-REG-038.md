# TC-REG-038 — API tạo tài khoản thành công trả 201
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Smoke @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Chưa có tài khoản `qa.api038@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Body (multipart/form, định dạng Chờ Q-06): email `qa.api038@example.com`, password PW_VALID, avatar AV-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với dữ liệu trên | Mã 201 (giả định); body có ID người dùng và email `qa.api038@example.com`; body không chứa trường mật khẩu |
| 2 | Gửi lại cùng request | Mã 409 (giả định), nội dung lỗi "Email đã được sử dụng" |

## Ghi chú
- Endpoint, mã trạng thái và định dạng body là giả định tới khi tech design duyệt (Q-06).

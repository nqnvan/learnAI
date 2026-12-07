# TC-REG-039 — API từ chối ảnh sai định dạng và ảnh quá 2 MB
- **Story/AC**: US-901-AC3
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
- Chưa có tài khoản `qa.api039@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.api039@example.com`, mật khẩu PW_VALID; ảnh AV-05 (GIF) và AV-04 (2.097.153 byte).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` kèm AV-05 | Mã 4xx (400 hoặc 422, giả định, Chờ Q-06), body nêu lỗi ở trường ảnh; không có 5xx |
| 2 | Gửi `POST /api/users (giả định)` kèm AV-04 | Mã 4xx (400/422 hoặc 413, Chờ Q-06), body nêu lỗi ở trường ảnh; không có 5xx |
| 3 | Truy vấn người dùng theo `qa.api039@example.com` | 0 bản ghi |

## Ghi chú
- Mã chính xác Chờ Q-06; khi tech design duyệt, chốt mã và bỏ nhãn giả định (review delta).

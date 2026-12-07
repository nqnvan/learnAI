# TC-REG-007 — File PDF bị từ chối ở trường ảnh
- **Story/AC**: US-901-AC3
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new007@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new007@example.com`; file AV-06 (`avatar-doc.pdf`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-06 | Form nhận file hoặc báo lỗi ngay |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường ảnh (câu chữ: Chờ Q-03); không chuyển trang |
| 3 | Truy vấn người dùng theo email `qa.new007@example.com` | 0 bản ghi |

## Ghi chú
- Q-03, Q-01 (bước chuẩn bị).

# TC-REG-008 — File giả ảnh (nội dung không phải ảnh, đuôi .jpg)
- **Story/AC**: US-901-AC3
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new008@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new008@example.com`; file AV-07 (`fake-image.jpg`, văn bản thuần 64 byte, không chạy được).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-07 | Form nhận file hoặc báo lỗi ngay |
| 2 | Bấm "Đăng ký" | Chờ Q-05 (đề xuất A-05: kiểm theo nội dung, hiện lỗi tại trường ảnh, không chuyển trang) |
| 3 | Truy vấn người dùng theo email `qa.new008@example.com` | Chờ Q-05 (đề xuất A-05: 0 bản ghi) |

## Ghi chú
- Chỉ kiểm validation cơ bản (file vô hại), không phải kiểm thử khai thác. Phụ thuộc Q-05.

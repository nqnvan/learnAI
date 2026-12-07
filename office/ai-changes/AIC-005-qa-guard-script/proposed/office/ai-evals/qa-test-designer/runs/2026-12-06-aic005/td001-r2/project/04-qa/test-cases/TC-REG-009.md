# TC-REG-009 — File ảnh 0 byte đuôi .png
- **Story/AC**: US-901-AC3
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new009@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new009@example.com`; file AV-08 (`empty.png`, 0 byte).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-08 | Form nhận file hoặc báo lỗi ngay |
| 2 | Bấm "Đăng ký" | Chờ Q-05 (đề xuất A-05: hiện lỗi tại trường ảnh, không chuyển trang) |
| 3 | Truy vấn người dùng theo email `qa.new009@example.com` | Chờ Q-05 (đề xuất A-05: 0 bản ghi) |

## Ghi chú
- Phụ thuộc Q-05.

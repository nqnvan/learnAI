# TC-REG-010 — Ảnh PNG hợp lệ có đuôi chữ hoa .PNG
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new010@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new010@example.com`; file AV-09 (`AVATAR-UPPER.PNG`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-09 | Chờ Q-05 (đề xuất A-05: chấp nhận, không lỗi tại trường ảnh) |
| 2 | Bấm "Đăng ký" | Chờ Q-05 (đề xuất A-05: tài khoản tạo, chuyển trang chào mừng) |

## Ghi chú
- Phụ thuộc Q-05, Q-06.

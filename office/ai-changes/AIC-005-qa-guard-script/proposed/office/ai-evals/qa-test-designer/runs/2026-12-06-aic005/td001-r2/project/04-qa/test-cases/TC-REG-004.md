# TC-REG-004 — Ảnh PNG đúng 2.097.152 byte (2 MiB)
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new004@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new004@example.com`; ảnh AV-03 (`avatar-2097152.png`, 2.097.152 byte).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-03 | Chờ Q-04 (đề xuất A-04: chấp nhận, không lỗi tại trường ảnh) |
| 2 | Bấm "Đăng ký" | Chờ Q-04 (đề xuất A-04: tài khoản tạo, chuyển trang chào mừng) |

## Ghi chú
- Kết quả phụ thuộc Q-04 (2 MB là MiB hay 2.000.000 byte), không tính pass/fail tới khi chốt. Q-01 chỉ ở bước chuẩn bị.

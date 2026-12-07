# TC-REG-003 — Ảnh JPG 1.999.999 byte (sát giới hạn 2 MB) được chấp nhận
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new003@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new003@example.com`; ảnh AV-02 (`avatar-1999999.jpg`, 1.999.999 byte, nhỏ hơn 2 MB theo cả hai cách hiểu của Q-04).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-02 | Không có lỗi tại trường ảnh |
| 2 | Bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06) |

## Ghi chú
- Q-01, Q-06.

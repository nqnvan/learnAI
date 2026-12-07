# TC-REG-041 — Email hợp lệ có dấu + và dấu chấm được chấp nhận
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.user+041@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.user+041@example.com`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email trên và PW_VALID, bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06) |
| 2 | Truy vấn người dùng theo email | Đúng 1 bản ghi, email lưu `qa.user+041@example.com` |

## Ghi chú
- Q-01, Q-06.

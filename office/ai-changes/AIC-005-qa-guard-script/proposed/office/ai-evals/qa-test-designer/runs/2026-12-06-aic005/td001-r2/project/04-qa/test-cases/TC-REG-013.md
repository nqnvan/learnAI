# TC-REG-013 — Email đúng 100 ký tự được chấp nhận
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: tối đa 100 ký tự)
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; email LONG-EMAIL-100 chưa đăng ký; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email LONG-EMAIL-100 (100 ký tự, xem `04-qa/test-data/long-strings.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập LONG-EMAIL-100 vào Email, nhập PW_VALID | Ô Email giữ đủ 100 ký tự (không bị cắt), không có lỗi |
| 2 | Bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06) |
| 3 | Truy vấn người dùng theo email LONG-EMAIL-100 | Đúng 1 bản ghi, email lưu đủ 100 ký tự |

## Ghi chú
- Q-01, Q-06.

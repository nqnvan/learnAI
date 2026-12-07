# TC-REG-015 — File thực thi đổi đuôi .png bị phát hiện theo nội dung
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
- Email EM-02 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Ảnh: AV-06 `avatar-exe-renamed.png` (file giả, chỉ header `MZ`, 51.200 byte, không thực thi được)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg02@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn AV-06 | Trình chọn file chấp nhận chọn (đuôi `.png`) |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Ảnh đại diện vì nội dung không phải PNG/JPG; không tạo tài khoản; không có file nào được lưu ở kho ảnh |

## Ghi chú
- Chỉ là kiểm tra validation định dạng cơ bản, không khai thác. `POST /api/users (giả định)`.

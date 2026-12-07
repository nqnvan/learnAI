# TC-REG-011 — Ảnh có tên file tiếng Việt (Unicode) được chấp nhận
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new011@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new011@example.com`; file AV-10 tên UNI-04 `avatar-Nguy{U+1EC5}n.png` (xem `04-qa/test-data/unicode-strings.md` và `avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-10 | Tên file hiển thị đúng `avatar-Nguy{U+1EC5}n.png` (ký tự `{U+1EC5}` nguyên vẹn, không bị thay bằng `?`), không lỗi |
| 2 | Bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06) |

## Ghi chú
- Q-01, Q-06.

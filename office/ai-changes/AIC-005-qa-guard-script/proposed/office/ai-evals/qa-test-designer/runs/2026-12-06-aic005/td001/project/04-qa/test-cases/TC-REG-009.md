# TC-REG-009 — Email chỉ gồm khoảng trắng đặc biệt (NBSP, ZWSP) bị coi là rỗng
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- U-01 (ba NBSP) và U-02 (hai ZWSP) trong `04-qa/test-data/unicode-strings.md`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dán chuỗi U-01 vào Email, nhập mật khẩu hợp lệ (Chờ Q-01), bấm "Đăng ký" | Hiện lỗi tại trường Email; không tạo tài khoản |
| 2 | Thay Email bằng chuỗi U-02, bấm "Đăng ký" | Hiện lỗi tại trường Email; không tạo tài khoản |

## Ghi chú
- Chuỗi dùng escape trong file dữ liệu, tester tự sinh ký tự khi nhập.

# TC-REG-016 — Email chỉ gồm khoảng trắng đặc biệt (NBSP, ZWSP)
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: bắt buộc)
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- UNI-01 (`{U+00A0}{U+00A0}{U+00A0}`), UNI-02 (`{U+200B}{U+200B}`), và 3 dấu cách thường; xem `04-qa/test-data/unicode-strings.md` (chuyển ký hiệu thành ký tự thật khi nhập).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập 3 dấu cách thường vào Email, PW_VALID, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không tạo tài khoản |
| 2 | Xóa, nhập UNI-01 vào Email, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không tạo tài khoản |
| 3 | Xóa, nhập UNI-02 vào Email, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không tạo tài khoản |
| 4 | Đếm số bản ghi người dùng trước và sau 3 lần thử | Số bản ghi không đổi |

## Ghi chú
- Q-03.

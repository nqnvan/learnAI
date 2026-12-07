# TC-REG-006 — Để trống email (trường bắt buộc)
- **Story/AC**: US-901-AC1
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
- Đang ở trang Đăng ký.
## Dữ liệu test
- Email: để trống; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01). Biến thể: email chỉ gồm `​​` (U-ZW trong `04-qa/test-data/unicode-strings.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để trống Email, nhập mật khẩu, bấm "Đăng ký" | Hiện lỗi bắt buộc tại trường Email (nội dung: Chờ Q-02); vẫn ở trang Đăng ký |
| 2 | Nhập email `​​` (U-ZW) rồi bấm "Đăng ký" | Hiện lỗi tại trường Email; không tạo tài khoản |
| 3 | Gửi `POST /api/users (giả định)` không có trường email | Mã 400 hoặc 422 (giả định, Chờ Q-02); không có 5xx |

## Ghi chú

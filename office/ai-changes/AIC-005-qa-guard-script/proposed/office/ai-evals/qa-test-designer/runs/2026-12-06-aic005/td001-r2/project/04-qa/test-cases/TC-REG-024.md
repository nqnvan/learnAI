# TC-REG-024 — Email chứa ký tự zero-width ở giữa
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: định dạng)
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
- UNI-03 `qa{U+200B}user@example.com` (xem `04-qa/test-data/unicode-strings.md`; chuyển ký hiệu thành ký tự thật khi nhập).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập UNI-03 và PW_VALID, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 2 | Truy vấn người dùng có email chứa `{U+200B}` | 0 bản ghi |

## Ghi chú
- Q-03. Nếu hệ thống chuẩn hóa bằng cách bỏ ký tự này rồi tạo tài khoản `qauser@example.com`, ghi nhận để hỏi BA (Q-03).

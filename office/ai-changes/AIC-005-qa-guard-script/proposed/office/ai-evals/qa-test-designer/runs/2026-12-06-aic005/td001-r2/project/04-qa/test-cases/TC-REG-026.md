# TC-REG-026 — Để trống Mật khẩu (bắt buộc)
- **Story/AC**: US-901-AC4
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new026@example.com`.
## Dữ liệu test
- Email `qa.new026@example.com`; mật khẩu để trống (0 ký tự).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, để trống mật khẩu, bấm "Đăng ký" | Hiện lỗi tại trường mật khẩu (câu chữ: Chờ Q-03/Q-01); không chuyển trang |
| 2 | Truy vấn người dùng theo email `qa.new026@example.com` | 0 bản ghi |

## Ghi chú
- Vì "bắt buộc" đã có trong bảng Trường nên kết quả không phụ thuộc giá trị chính sách Q-01; chỉ câu chữ lỗi chờ Q-03.

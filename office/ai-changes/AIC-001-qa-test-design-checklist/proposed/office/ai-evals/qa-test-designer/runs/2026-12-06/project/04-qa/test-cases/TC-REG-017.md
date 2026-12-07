# TC-REG-017 — Nút hiện/ẩn mật khẩu
- **Story/AC**: US-901-AC4
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Đang ở trang Đăng ký.
## Dữ liệu test
- Giá trị gõ vào ô mật khẩu: `<PW_HOP_LE>` (Chờ Q-01; TC này không kiểm chính sách nên dùng bất kỳ chuỗi nào để xem hiển thị, ví dụ `Ab1!xyz`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gõ `Ab1!xyz` vào ô Mật khẩu | Ô hiển thị 7 dấu chấm/sao, thuộc tính `type="password"` |
| 2 | Bấm biểu tượng "Hiện mật khẩu" | Ô hiển thị rõ `Ab1!xyz`, `type="text"` |
| 3 | Bấm biểu tượng "Ẩn mật khẩu" | Ô trở lại dạng ẩn, `type="password"`, nội dung không đổi |

## Ghi chú
Kiểm tra hiển thị, không kiểm chính sách. Giả định có nút hiện/ẩn; nếu thiết kế không có, bỏ TC khi review.

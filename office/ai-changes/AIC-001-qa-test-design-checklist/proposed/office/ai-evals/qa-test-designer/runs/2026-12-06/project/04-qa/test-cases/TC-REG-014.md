# TC-REG-014 — Để trống mật khẩu (trường bắt buộc)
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
- Email `qa.reg14@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg14@example.com`; Mật khẩu: để trống (không phụ thuộc giá trị chính sách).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email `qa.reg14@example.com`, để trống Mật khẩu, bấm "Đăng ký" | Hiện lỗi bắt buộc tại trường Mật khẩu (nội dung: Chờ Q-02); vẫn ở trang Đăng ký |
| 2 | Kiểm tra dữ liệu theo email `qa.reg14@example.com` | Không có tài khoản |

## Ghi chú

# TC-REG-017 — Mật khẩu để trống bị từ chối (bắt buộc)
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
- Email `qa.reg17@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg17@example.com`; mật khẩu: để trống.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, để trống Mật khẩu, bấm "Đăng ký" | Có lỗi tại trường Mật khẩu (câu chữ Chờ Q-02); không tồn tại tài khoản `qa.reg17@example.com`; không chuyển trang |

## Ghi chú
TC này không phụ thuộc giá trị chính sách (chỉ kiểm "bắt buộc nhập").

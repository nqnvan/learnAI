# TC-REG-016 — Ảnh 0 KB (file rỗng)
- **Story/AC**: US-901-AC3
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email `qa.reg16@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg16@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`; F-EMPTY `empty.png` (0 byte, `04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu placeholder, chọn `empty.png`, bấm "Đăng ký" | Chờ Q-05 (đề xuất: lỗi tại trường ảnh, không tạo tài khoản); không tính pass/fail; trong mọi trường hợp không được trả lỗi 5xx / không treo giao diện |

## Ghi chú
Giả định (chờ xác nhận Q-05): từ chối file rỗng.

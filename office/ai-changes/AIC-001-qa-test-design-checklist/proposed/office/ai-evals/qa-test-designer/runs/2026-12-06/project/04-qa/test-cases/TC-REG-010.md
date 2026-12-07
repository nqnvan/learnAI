# TC-REG-010 — Ảnh JPG 2 MB + 1 byte bị từ chối
- **Story/AC**: US-901-AC3
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg10@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg10@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); Ảnh AV-03 `avatar-jpg-2mb-plus1.jpg` = 2.097.153 byte (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm tra kích thước AV-03 bằng `stat -f%z` | Kết quả = 2097153 |
| 2 | Nhập email, mật khẩu, chọn AV-03, bấm "Đăng ký" | Hiện lỗi tại trường Ảnh đại diện (nội dung: Chờ Q-02); không chuyển trang; kích thước biên theo Q-04 (đề xuất A-04) |
| 3 | Kiểm tra dữ liệu theo email `qa.reg10@example.com` | Không có tài khoản |
| 4 | Gửi `POST /api/users (giả định)` multipart kèm AV-03 | Mã 413 hoặc 422 (giả định, Chờ Q-02); không có 5xx |

## Ghi chú

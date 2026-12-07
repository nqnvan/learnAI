# TC-REG-009 — Ảnh JPG đúng 2 MB (biên trên) được chấp nhận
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
- Email `qa.reg09@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg09@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); Ảnh AV-02 `avatar-jpg-2mb-exact.jpg` = 2.097.152 byte (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm tra kích thước AV-02 bằng `stat -f%z avatar-jpg-2mb-exact.jpg` | Kết quả = 2097152 |
| 2 | Nhập email, mật khẩu, chọn AV-02, bấm "Đăng ký" | Chờ Q-04 (đề xuất A-04: 2 MB = 2.097.152 byte): tài khoản được tạo, chuyển trang chào mừng, không lỗi ở trường ảnh |

## Ghi chú
Kết quả bước 2 phụ thuộc Q-04 (không chặn).

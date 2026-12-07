# TC-REG-011 — Ảnh định dạng GIF bị từ chối
- **Story/AC**: US-901-AC3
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
- Email `qa.reg11@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg11@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); Ảnh AV-04 `avatar-gif.gif` (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu, chọn AV-04, bấm "Đăng ký" | Hiện lỗi tại trường Ảnh đại diện (nội dung: Chờ Q-02); vẫn ở trang Đăng ký |
| 2 | Kiểm tra dữ liệu theo email `qa.reg11@example.com` | Không có tài khoản |

## Ghi chú

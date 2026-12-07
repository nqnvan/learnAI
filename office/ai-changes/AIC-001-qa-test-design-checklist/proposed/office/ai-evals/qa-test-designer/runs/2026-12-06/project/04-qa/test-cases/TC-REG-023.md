# TC-REG-023 — Ảnh có tên file tiếng Việt có dấu (NFC và NFD)
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Email `qa.reg23a@example.com` và `qa.reg23b@example.com` chưa tồn tại.
## Dữ liệu test
- Tên file U-FN (NFC) và U-FN-NFD trong `04-qa/test-data/unicode-strings.md` (viết bằng escape); nội dung ảnh AV-07 (`04-qa/test-data/avatar-files.md`); Mật khẩu `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Đăng ký email `qa.reg23a@example.com` với file có tên U-FN | Tạo tài khoản, chuyển trang chào mừng; ảnh hiển thị đúng ở trang hồ sơ |
| 2 | Đăng ký email `qa.reg23b@example.com` với file có tên U-FN-NFD | Tạo tài khoản, chuyển trang chào mừng; ảnh hiển thị đúng; không có lỗi 5xx |

## Ghi chú

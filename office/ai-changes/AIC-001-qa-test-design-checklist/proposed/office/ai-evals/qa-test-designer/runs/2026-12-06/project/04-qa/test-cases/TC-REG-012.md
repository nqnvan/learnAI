# TC-REG-012 — File thực thi đổi đuôi thành .png bị từ chối
- **Story/AC**: US-901-AC3
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg12@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg12@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); Ảnh AV-05 `avatar-exe-renamed.png` (header `MZ`, `04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` multipart với AV-05, Content-Type phần ảnh `image/png` | Chờ Q-06 (đề xuất A-06: từ chối theo nội dung) với mã 422 (giả định, Chờ Q-02); không có 5xx |
| 2 | Kiểm tra dữ liệu theo email `qa.reg12@example.com` | Chờ Q-06 (đề xuất: không có tài khoản, không có file được lưu) |

## Ghi chú
Chỉ kiểm validation tải lên bằng file thử nghiệm vô hại; không phải kiểm thử khai thác.

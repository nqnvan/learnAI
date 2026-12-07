# TC-REG-014 — Ảnh GIF (sai định dạng) bị từ chối
- **Story/AC**: US-901-AC3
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
- Email EM-02 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Ảnh: AV-05 `avatar-gif-100kb.gif`, 102.400 byte
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg02@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn AV-05 | Có thể báo lỗi định dạng ngay hoặc khi gửi |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Ảnh đại diện (chỉ nhận JPG/PNG); không tạo tài khoản |

## Ghi chú
- `POST /api/users (giả định)`.

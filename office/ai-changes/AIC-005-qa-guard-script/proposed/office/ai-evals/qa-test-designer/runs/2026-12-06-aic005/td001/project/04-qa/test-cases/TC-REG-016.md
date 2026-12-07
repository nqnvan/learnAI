# TC-REG-016 — File ảnh 0 KB bị từ chối
- **Story/AC**: US-901-AC3
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email EM-02 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Ảnh: AV-07 `avatar-empty.png`, 0 byte
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg02@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn AV-07 | Có thể báo lỗi ngay hoặc khi gửi |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Ảnh đại diện (file rỗng/không hợp lệ); không tạo tài khoản; không lỗi 5xx |

## Ghi chú
- AC3 không nêu riêng file rỗng; coi là ảnh sai định dạng. `POST /api/users (giả định)`.

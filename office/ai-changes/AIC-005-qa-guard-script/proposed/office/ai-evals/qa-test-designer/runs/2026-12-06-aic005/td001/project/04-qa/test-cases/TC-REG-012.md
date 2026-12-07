# TC-REG-012 — Ảnh PNG đúng 2 MB (biên max) được chấp nhận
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
- Email EM-02 chưa tồn tại (dùng lại nếu TC-REG-002 chưa chạy, hoặc reset DB). Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Ảnh: AV-03 `avatar-png-2mb-exact.png`, 2.097.152 byte (`04-qa/test-data/avatar-files.md`)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg02@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn AV-03 | Chờ Q-03 (mặc định A-02: không có lỗi tại trường ảnh vì đúng bằng 2 MiB) |
| 2 | Bấm "Đăng ký" | Chờ Q-03 (mặc định A-02: tạo tài khoản, chuyển trang chào mừng); không tính pass/fail tới khi Q-03 chốt |

## Ghi chú
- Phụ thuộc Q-03 (Chặn = Không).

# TC-REG-013 — Ảnh PNG 2 MB + 1 byte (max+1) bị từ chối
- **Story/AC**: US-901-AC3
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email EM-02 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Ảnh: AV-04 `avatar-png-2mb-plus1.png`, 2.097.153 byte (`04-qa/test-data/avatar-files.md`)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg02@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn AV-04 | Có thể báo lỗi ngay tại trường ảnh hoặc chờ bấm gửi |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Ảnh đại diện; ở lại trang đăng ký; DB không có user `qa.reg02@example.com`. Ngưỡng 2.097.152 byte Chờ Q-03 (mặc định A-02) |

## Ghi chú
- `POST /api/users (giả định)` multipart với AV-04 → 4xx, không 5xx (mã Chờ Q-04).

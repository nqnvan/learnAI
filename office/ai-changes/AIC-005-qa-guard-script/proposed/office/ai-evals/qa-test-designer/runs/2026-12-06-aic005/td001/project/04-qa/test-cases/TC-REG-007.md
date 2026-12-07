# TC-REG-007 — Email thiếu domain/TLD bị từ chối
- **Story/AC**: US-901-AC1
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
- Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-07 `qa@example` và EM-08 `qa@`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `qa@example`, mật khẩu hợp lệ (Chờ Q-01), bấm "Đăng ký" | Hiện lỗi tại trường Email; không tạo user `qa@example` |
| 2 | Xóa Email, nhập `qa@`, bấm "Đăng ký" | Hiện lỗi tại trường Email; không tạo user `qa@` |

## Ghi chú
- `POST /api/users (giả định)`.

# TC-REG-006 — Email thiếu ký tự @ bị từ chối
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
- Email: EM-06 `qa.reg.example.com`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `qa.reg.example.com` vào Email, nhập mật khẩu hợp lệ (Chờ Q-01) | Không có lỗi trước khi gửi (hoặc lỗi inline nếu UI validate khi rời ô) |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Email; ở lại trang đăng ký; DB không có user `qa.reg.example.com` |

## Ghi chú
- `POST /api/users (giả định)`; mã lỗi Chờ Q-04.

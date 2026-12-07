# TC-REG-008 — Email để trống (trường bắt buộc) bị từ chối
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
- Email: rỗng; mật khẩu: Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để trống Email, nhập mật khẩu hợp lệ (Chờ Q-01), bấm "Đăng ký" | Hiện lỗi bắt buộc tại trường Email; không tạo tài khoản; ở lại trang đăng ký |

## Ghi chú
- `POST /api/users (giả định)` thiếu `email` → 4xx (Chờ Q-04), xem TC-REG-024.

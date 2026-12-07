# TC-REG-018 — Email thiếu domain hoặc TLD
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: định dạng)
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
- Trang Đăng ký mở; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa@` và `qa@example`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `qa@`, PW_VALID, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 2 | Xóa, nhập `qa@example`, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 3 | Đếm số bản ghi người dùng trước và sau 2 lần thử | Số bản ghi không đổi |

## Ghi chú
- Q-03.

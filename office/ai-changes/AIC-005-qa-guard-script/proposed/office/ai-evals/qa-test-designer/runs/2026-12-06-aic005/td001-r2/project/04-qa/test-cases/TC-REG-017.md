# TC-REG-017 — Email thiếu ký tự @
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: định dạng)
- **Loại**: Negative
- **Ưu tiên**: P1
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
- Email `qa.user01example.com`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email `qa.user01example.com`, PW_VALID, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 2 | Truy vấn người dùng theo email `qa.user01example.com` | 0 bản ghi |

## Ghi chú
- Q-03.

# TC-REG-015 — Để trống Email (bắt buộc)
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: bắt buộc)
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
- Trang Đăng ký mở; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email: để trống (0 ký tự); mật khẩu PW_VALID.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để trống Email, nhập PW_VALID | Không có lỗi trước khi gửi (hoặc lỗi tức thì cạnh trường Email, câu chữ Chờ Q-03) |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường Email (câu chữ: Chờ Q-03); không chuyển trang |
| 3 | Đếm số bản ghi người dùng trước và sau thao tác | Số bản ghi không đổi |

## Ghi chú
- Q-03.

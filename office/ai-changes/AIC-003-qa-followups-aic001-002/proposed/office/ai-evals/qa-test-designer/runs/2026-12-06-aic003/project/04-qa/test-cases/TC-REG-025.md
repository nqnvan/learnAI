# TC-REG-025 — Gửi form trống: focus chuyển tới trường lỗi đầu tiên, điều hướng bằng bàn phím
- **Story/AC**: US-901-AC4
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có (kiểm focus tự động; viền focus nhìn thấy kiểm tay)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở, các ô trống.
## Dữ liệu test
- Không nhập dữ liệu.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhấn Tab từ đầu trang | Thứ tự focus: Email, Mật khẩu, Ảnh đại diện, nút "Đăng ký"; mỗi phần tử có viền focus nhìn thấy |
| 2 | Tại nút "Đăng ký" nhấn Enter | Lỗi hiển thị cạnh trường Email và Mật khẩu; focus nằm ở ô Email (trường lỗi đầu tiên); không có lỗi ở trường Ảnh (tùy chọn) |

## Ghi chú
Câu chữ lỗi chờ Q-02.

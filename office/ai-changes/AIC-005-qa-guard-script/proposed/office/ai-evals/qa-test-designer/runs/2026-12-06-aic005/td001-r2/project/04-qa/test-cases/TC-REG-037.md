# TC-REG-037 — Điều hướng bằng bàn phím và focus vào trường lỗi
- **Story/AC**: US-901-AC4
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở, con trỏ ở đầu trang; chỉ dùng bàn phím.
## Dữ liệu test
- Email `qa.new037@example.com`; mật khẩu để trống.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhấn Tab liên tiếp từ đầu trang | Thứ tự focus: Email, Mật khẩu, Ảnh đại diện, nút "Đăng ký"; viền focus nhìn thấy ở mỗi phần tử |
| 2 | Tại Email gõ `qa.new037@example.com`, Tab tới nút "Đăng ký", nhấn Enter | Form gửi đi; hiện lỗi mật khẩu bắt buộc |
| 3 | Quan sát focus sau khi lỗi hiện | Focus nằm ở trường Mật khẩu; lỗi hiển thị gần trường và đọc được bởi trình đọc màn hình (có liên kết `aria-describedby` hoặc tương đương) |
| 4 | Tại nút "Đăng ký" nhấn Space | Hành vi giống nhấn Enter (gửi form, không tạo tài khoản vì mật khẩu trống) |

## Ghi chú
- Không phụ thuộc Q-01 (mật khẩu trống). Câu chữ lỗi: Q-03.

# TC-REG-021 — Điền và gửi form chỉ bằng bàn phím
- **Story/AC**: US-901-AC1
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Một phần (thứ tự Tab và viền focus kiểm tay)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Email `qa.reg21@example.com` chưa tồn tại. Chỉ dùng bàn phím.
## Dữ liệu test
- Email `qa.reg21@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); bỏ trống ảnh ở lượt đầu.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tải trang, bấm Tab lần lượt | Focus đi theo thứ tự Email, Mật khẩu, Ảnh đại diện, nút "Đăng ký"; mỗi phần tử có viền focus nhìn thấy |
| 2 | Bấm Shift+Tab một lần từ nút "Đăng ký" | Focus quay về trường Ảnh đại diện |
| 3 | Để trống Email, focus nút "Đăng ký", bấm Enter | Hiện lỗi tại trường Email và focus chuyển vào trường Email |
| 4 | Nhập đủ email, mật khẩu, focus nút "Đăng ký", bấm Enter | Form được gửi; chuyển tới trang chào mừng |

## Ghi chú

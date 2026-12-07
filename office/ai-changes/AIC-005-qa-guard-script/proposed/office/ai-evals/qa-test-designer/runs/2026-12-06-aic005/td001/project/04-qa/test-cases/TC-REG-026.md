# TC-REG-026 — Điều hướng bàn phím và focus vào trường lỗi
- **Story/AC**: US-901-AC4
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có (một phần: thứ tự Tab tự động được; đọc lỗi bằng trình đọc màn hình làm tay)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang đăng ký đã mở, con trỏ ở đầu trang.
## Dữ liệu test
- Email: EM-01 `qa.reg01@example.com`; mật khẩu: để trống (lỗi bắt buộc, không phụ thuộc Q-01)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhấn Tab lần lượt từ đầu trang | Focus đi theo thứ tự Email, Mật khẩu, Ảnh đại diện, nút "Đăng ký"; mỗi phần tử có viền focus nhìn thấy |
| 2 | Nhập Email `qa.reg01@example.com`, để trống Mật khẩu, nhấn Enter | Form gửi; hiện lỗi bắt buộc gần trường Mật khẩu; focus chuyển vào ô Mật khẩu |

## Ghi chú
- Không có payload tấn công.

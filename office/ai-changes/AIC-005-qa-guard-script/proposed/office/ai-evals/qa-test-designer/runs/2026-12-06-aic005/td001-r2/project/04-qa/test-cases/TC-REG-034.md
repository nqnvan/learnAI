# TC-REG-034 — Bấm "Đăng ký" hai lần liên tiếp chỉ tạo một tài khoản
- **Story/AC**: US-901-AC1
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new034@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
- Giả lập mạng chậm (DevTools Network throttling "Slow 3G") để nút còn trạng thái đang xử lý.
## Dữ liệu test
- Email `qa.new034@example.com`; PW_VALID; ảnh AV-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, PW_VALID, chọn AV-01 | Form sẵn sàng, không lỗi |
| 2 | Double-click nhanh nút "Đăng ký" (2 lần trong 300 ms) | Nút chuyển sang vô hiệu/đang xử lý sau lần bấm đầu; Network chỉ ghi 1 request tạo tài khoản |
| 3 | Chờ xử lý xong | Chuyển trang chào mừng (URL: Chờ Q-06), không có thông báo lỗi trùng email |
| 4 | Đếm bản ghi người dùng với email `qa.new034@example.com` | Đúng 1 bản ghi |

## Ghi chú
- Q-01, Q-06.

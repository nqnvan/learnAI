# TC-REG-033 — Mật khẩu không xuất hiện trong URL, phản hồi và thông báo lỗi
- **Story/AC**: US-901-AC2
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần (bước 1-3 tự động được; bước 4 kiểm tay log máy chủ)
- **Loại automation**: UI
- **Tags**: @Security @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Tài khoản `qa.exist01@example.com` đã tồn tại; trình duyệt mở DevTools tab Network.
- PW_VALID (Chờ Q-01; bước chuẩn bị). Đặt giá trị dò tìm: chọn một mật khẩu duy nhất để tìm kiếm, ví dụ ghi lại làm PW_PROBE.
## Dữ liệu test
- Email `qa.exist01@example.com` (cố ý trùng để có thông báo lỗi); mật khẩu PW_PROBE (= PW_VALID).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_PROBE, bấm "Đăng ký" (nhận lỗi trùng email) | Hiện "Email đã được sử dụng"; thanh địa chỉ không chứa PW_PROBE hay `password=` |
| 2 | Trong tab Network, xem URL (query string) của request gửi đi | Không có PW_PROBE trong URL; mật khẩu chỉ nằm trong body |
| 3 | Xem body phản hồi và nội dung thông báo lỗi | Không chứa PW_PROBE |
| 4 | Tìm PW_PROBE trong log ứng dụng máy chủ của khoảng thời gian thử | 0 kết quả |

## Ghi chú
- Kiểm tra cơ bản đầu vào, không khai thác; không cần scope.md. Q-01 chỉ ở bước chuẩn bị. Bước 4 cần quyền truy cập log (thực hiện tay).

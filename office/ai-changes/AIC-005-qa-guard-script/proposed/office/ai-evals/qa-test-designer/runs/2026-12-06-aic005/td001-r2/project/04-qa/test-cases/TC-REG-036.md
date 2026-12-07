# TC-REG-036 — Mất mạng đúng lúc bấm "Đăng ký", sau đó gửi lại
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new036@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new036@example.com`; PW_VALID; ảnh AV-11.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, PW_VALID, chọn AV-11; bật Offline trong DevTools Network | Form giữ nguyên dữ liệu |
| 2 | Bấm "Đăng ký" | Hiện thông báo lỗi mạng rõ ràng (câu chữ: Chờ Q-03); giao diện không treo, nút bấm lại được; không chuyển trang |
| 3 | Bật mạng lại, bấm "Đăng ký" | Tài khoản tạo, chuyển trang chào mừng (URL: Chờ Q-06) |
| 4 | Đếm bản ghi với email `qa.new036@example.com` | Đúng 1 bản ghi |

## Ghi chú
- Q-01, Q-03, Q-06. Thời gian timeout/retry không có trong AC: nếu cần kiểm thì hỏi BA.

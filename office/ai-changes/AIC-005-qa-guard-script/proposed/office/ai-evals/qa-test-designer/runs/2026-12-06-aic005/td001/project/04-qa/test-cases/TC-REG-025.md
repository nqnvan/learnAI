# TC-REG-025 — Mất mạng khi bấm "Đăng ký" không treo giao diện và không tạo bản ghi trùng
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có (một phần: giả lập offline tự động được; đánh giá thông báo làm tay)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email EM-13 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-13 `qa.reg13@example.com`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg13@example.com` và mật khẩu hợp lệ (Chờ Q-01); trong DevTools đặt Network = Offline | Form vẫn hiển thị đủ dữ liệu đã nhập |
| 2 | Bấm "Đăng ký" | Hiện thông báo lỗi kết nối; giao diện không treo, nút "Đăng ký" bấm lại được (thời gian timeout: Chờ Q-04, chưa có trong AC); DB không có user |
| 3 | Đặt Network = Online, bấm "Đăng ký" lại | Tạo thành công đúng 1 user `qa.reg13@example.com`, chuyển trang chào mừng |

## Ghi chú
- `POST /api/users (giả định)`.

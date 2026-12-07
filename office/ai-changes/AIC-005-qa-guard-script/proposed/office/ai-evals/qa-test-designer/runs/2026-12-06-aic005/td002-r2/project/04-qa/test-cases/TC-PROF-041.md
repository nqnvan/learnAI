# TC-PROF-041 — Bấm "Lưu" hai lần liên tiếp chỉ gửi một yêu cầu
- **Story/AC**: US-902-AC1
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; mở DevTools tab Network (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Sáu`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập các trường hợp lệ | Không có lỗi |
| 2 | Double-click nhanh nút "Lưu" (2 lần trong < 300 ms) | Tab Network có đúng 1 yêu cầu `PUT /api/profile (giả định)`; nút "Lưu" bị vô hiệu trong lúc xử lý |
| 3 | Quan sát thông báo và tải lại trang | Chỉ hiện một thông báo "Đã lưu hồ sơ"; Họ tên `Lê Minh Khoa Sáu`; không có lỗi 409/5xx |

## Ghi chú
Khôi phục Họ tên sau khi chạy.

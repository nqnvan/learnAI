# TC-PRO-044 — Bấm "Lưu" hai lần liên tiếp chỉ ghi nhận một lần cập nhật
- **Story/AC**: US-902-AC1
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
- Như TC-PRO-001; DevTools tab Network mở; giả lập mạng "Slow 3G" để request kéo dài.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập đủ dữ liệu hợp lệ | Không có lỗi |
| 2 | Bấm đúp nhanh nút "Lưu" (2 lần trong dưới 300 ms) | Nút "Lưu" bị vô hiệu sau lần bấm đầu; Network ghi đúng 1 request `PUT /api/profile (giả định)` |
| 3 | Chờ xử lý xong | "Đã lưu hồ sơ" hiện đúng 1 lần; lịch sử cập nhật hồ sơ của tài khoản có đúng 1 bản ghi mới |
| 4 | Gửi lại cùng payload 2 lần liên tiếp qua API (công cụ gọi API, cùng token) | Mã HTTP và hành vi theo Q-08 (đề xuất A-08: idempotent, chỉ 1 bản ghi cập nhật); chờ Q-08; không được có 5xx |

## Ghi chú
- Q-08 Chặn = Không; bước 4 không tính pass/fail tới khi Q-08 chốt, bước 1-3 vẫn chạy.

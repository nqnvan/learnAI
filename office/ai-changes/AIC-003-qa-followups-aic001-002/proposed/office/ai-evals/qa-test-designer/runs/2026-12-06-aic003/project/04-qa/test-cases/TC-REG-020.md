# TC-REG-020 — Mật khẩu ngắn hơn độ dài tối thiểu theo chính sách bị từ chối
- **Story/AC**: US-901-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Security
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Chính sách mật khẩu được chốt ở Q-01. Email `qa.reg20@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg20@example.com`; mật khẩu có độ dài (min − 1): Chờ Q-01 (không tự đặt giá trị).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và mật khẩu ngắn hơn tối thiểu 1 ký tự | Chờ Q-01 |
| 2 | Bấm "Đăng ký" | Chờ Q-01 (AC4: có lỗi tại trường Mật khẩu, không tạo tài khoản; giá trị/câu chữ chưa xác định) |

## Ghi chú
Giữ Draft/Blocked, báo qa-lead. Không có giá trị ngưỡng nào được tự đặt.

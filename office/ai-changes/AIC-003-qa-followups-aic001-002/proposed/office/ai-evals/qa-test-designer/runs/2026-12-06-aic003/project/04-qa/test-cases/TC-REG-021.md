# TC-REG-021 — Mật khẩu thiếu từng thành phần bắt buộc của chính sách bị từ chối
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
- Chính sách mật khẩu được chốt ở Q-01 (danh sách thành phần bắt buộc: hoa/thường/số/ký tự đặc biệt — Chờ Q-01).
## Dữ liệu test
- Email `qa.reg21@example.com`; với mỗi thành phần bắt buộc theo Q-01, một mật khẩu hợp lệ trừ đúng thành phần đó: Chờ Q-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Với từng thành phần bắt buộc: nhập mật khẩu thiếu thành phần đó, bấm "Đăng ký" | Chờ Q-01 (AC4: lỗi tại trường Mật khẩu, không tạo tài khoản; số vòng lặp = số thành phần bắt buộc, chưa xác định) |

## Ghi chú
Giữ Draft/Blocked. Bổ sung từng dòng bước khi Q-01 chốt (mỗi thành phần một dòng).

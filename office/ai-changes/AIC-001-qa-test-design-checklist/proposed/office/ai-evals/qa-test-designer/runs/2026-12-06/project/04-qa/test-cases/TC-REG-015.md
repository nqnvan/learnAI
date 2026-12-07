# TC-REG-015 — Mật khẩu vi phạm chính sách bị từ chối
- **Story/AC**: US-901-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg15@example.com` chưa tồn tại. **Blocked: Chờ Q-01 (Chặn = Có)**.
## Dữ liệu test
- Email `qa.reg15@example.com`; Mật khẩu `<PW_VI_PHAM_n>`: Chờ Q-01 (`04-qa/test-data/password-data.md`). Không tự đặt giá trị.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và mật khẩu `<PW_VI_PHAM_n>` (một yêu cầu bị vi phạm mỗi lượt), bấm "Đăng ký" | Chờ Q-01: hiện lỗi tại trường Mật khẩu (AC4); không tạo tài khoản. Không tính pass/fail |
| 2 | Kiểm tra dữ liệu theo email `qa.reg15@example.com` | Không có tài khoản (kết quả này đúng theo AC4 bất kể chính sách) |

## Ghi chú
Giữ `Draft` tới khi Q-01 chốt; báo qa-lead. Khi chốt: tách thành mỗi yêu cầu (độ dài min-1, thiếu hoa/thường/số/ký tự đặc biệt, max+1) một TC negative riêng.

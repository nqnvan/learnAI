# TC-REG-022 — Mật khẩu ở biên độ dài tối thiểu/tối đa theo chính sách
- **Story/AC**: US-901-AC4
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft (Blocked — chờ Q-01)
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression @Security
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Chính sách mật khẩu được chốt ở Q-01. Email `qa.reg22@example.com` chưa có tài khoản.
## Dữ liệu test
- Mật khẩu độ dài min, min − 1, max, max + 1: Chờ Q-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập mật khẩu độ dài đúng min, bấm "Đăng ký" | Chờ Q-01 (đề kỳ vọng: chấp nhận nếu đủ các thành phần) |
| 2 | Nhập mật khẩu độ dài max + 1, bấm "Đăng ký" | Chờ Q-01 (kỳ vọng: từ chối nếu chính sách có max) |

## Ghi chú
Giữ Draft/Blocked.

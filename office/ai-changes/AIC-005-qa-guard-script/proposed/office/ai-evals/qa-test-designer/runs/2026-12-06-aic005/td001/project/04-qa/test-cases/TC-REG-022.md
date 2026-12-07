# TC-REG-022 — Bấm "Đăng ký" hai lần liên tiếp chỉ tạo một tài khoản
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email EM-11 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-11 `qa.reg11@example.com`; ảnh: AV-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg11@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn AV-01 | Không có lỗi |
| 2 | Double-click nhanh nút "Đăng ký" (2 lần trong dưới 300 ms) | Nút bị vô hiệu sau lần bấm đầu; chỉ 1 request `POST /api/users (giả định)` trong tab Network |
| 3 | Chờ chuyển trang, đếm user email `qa.reg11@example.com` trong DB | Đúng 1 user; không hiện lỗi "Email đã được sử dụng" cho người dùng |

## Ghi chú
- Cặp với TC-REG-023 (mức API).

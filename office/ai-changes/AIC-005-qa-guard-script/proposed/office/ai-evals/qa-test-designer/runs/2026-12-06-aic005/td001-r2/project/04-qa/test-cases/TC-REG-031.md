# TC-REG-031 — Mật khẩu thiếu lần lượt từng thành phần bắt buộc
- **Story/AC**: US-901-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new031@example.com`.
## Dữ liệu test
- Email `qa.new031@example.com`; danh sách thành phần bắt buộc (chữ hoa, chữ thường, số, ký tự đặc biệt) Chờ Q-01; mỗi lần thử một mật khẩu thiếu đúng một thành phần.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Với mỗi thành phần bắt buộc theo Q-01, nhập mật khẩu thiếu đúng thành phần đó, bấm "Đăng ký" | Lỗi tại trường mật khẩu cho từng lần thử; không chuyển trang (Chờ Q-01) |
| 2 | Truy vấn người dùng theo email | 0 bản ghi |

## Ghi chú
- Blocked (Q-01, Chặn = Có). Khi Q-01 chốt: tách thành 1 TC mỗi thành phần.

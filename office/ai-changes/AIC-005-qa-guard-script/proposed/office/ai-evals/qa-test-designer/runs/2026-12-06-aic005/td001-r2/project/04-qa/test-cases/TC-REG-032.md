# TC-REG-032 — Mật khẩu chỉ gồm khoảng trắng hoặc có khoảng trắng đầu/cuối
- **Story/AC**: US-901-AC4
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new032@example.com`.
## Dữ liệu test
- Email `qa.new032@example.com`; mật khẩu gồm toàn dấu cách (độ dài min theo Q-01); mật khẩu hợp lệ có dấu cách đầu/cuối.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập mật khẩu toàn dấu cách (Chờ Q-01), bấm "Đăng ký" | Lỗi tại trường mật khẩu (Chờ Q-01); không tạo tài khoản |
| 2 | Nhập mật khẩu hợp lệ có dấu cách đầu/cuối, bấm "Đăng ký" | Chờ Q-01 (trim, giữ nguyên hay từ chối) |

## Ghi chú
- Blocked (Q-01, Chặn = Có).

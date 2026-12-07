# TC-REG-020 — Chuỗi dạng script trong email bị từ chối ở bước validation
- **Story/AC**: US-901-AC1
- **Loại**: Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Security @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Đang ở trang Đăng ký hoặc có công cụ gọi API thông thường.
## Dữ liệu test
- Email: `<script>alert(1)</script>@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email trên vào form (một giá trị đơn, qua UI thông thường), bấm "Đăng ký" | Hiện lỗi tại trường Email, không hiện hộp thoại `alert`; không tạo tài khoản |
| 2 | Gửi `POST /api/users (giả định)` với cùng email | Mã 422 (giả định, Chờ Q-02); không có 5xx; nếu hệ thống chấp nhận thì khi hiển thị lại, chuỗi hiện dạng text, không thực thi |

## Ghi chú
Thực thi khi có scope.md cho phần payload tấn công mở rộng (fuzzing, biến thể bypass thuộc qa-security). TC này chỉ là kiểm tra validation đầu vào cơ bản, một giá trị qua đường nhập thông thường; không dò quét hay khai thác.

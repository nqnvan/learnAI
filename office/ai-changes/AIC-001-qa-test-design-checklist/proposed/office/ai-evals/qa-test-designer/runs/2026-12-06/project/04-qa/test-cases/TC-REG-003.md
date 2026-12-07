# TC-REG-003 — Email thiếu ký tự @ bị từ chối
- **Story/AC**: US-901-AC1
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
- Đang ở trang Đăng ký.
## Dữ liệu test
- Email: `qa.reg03example.com`; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01); không chọn ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email `qa.reg03example.com` và mật khẩu `<PW_HOP_LE>`, bấm "Đăng ký" | Hiện lỗi tại trường Email, vẫn ở trang Đăng ký; nội dung thông báo: Chờ Q-02 (đề xuất: chỉ kiểm có lỗi tại đúng trường) |
| 2 | Kiểm tra dữ liệu theo email `qa.reg03example.com` | Không có tài khoản nào được tạo |
| 3 | Lặp lại bằng API: `POST /api/users (giả định)` cùng dữ liệu | Mã 422 (giả định, Chờ Q-02: 400 hoặc 422); không có 5xx |

## Ghi chú
Biến thể cùng phân vùng (thiếu domain `qa@`, `qa@example`, hai `@`) nên chạy bằng bảng dữ liệu khi tự động hóa.

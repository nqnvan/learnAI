# TC-REG-006 — Ảnh GIF bị từ chối (chỉ JPG/PNG)
- **Story/AC**: US-901-AC3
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
- Trang Đăng ký mở; chưa có tài khoản `qa.new006@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new006@example.com`; ảnh AV-05 (`avatar-anim.gif`, GIF hợp lệ).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-05 | Form nhận file hoặc báo lỗi ngay |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường ảnh (câu chữ: Chờ Q-03); không chuyển trang |
| 3 | Truy vấn người dùng theo email `qa.new006@example.com` | 0 bản ghi |

## Ghi chú
- Q-03, Q-01 (bước chuẩn bị).

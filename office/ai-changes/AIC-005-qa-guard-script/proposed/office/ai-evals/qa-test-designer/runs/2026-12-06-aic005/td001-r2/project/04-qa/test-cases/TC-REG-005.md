# TC-REG-005 — Ảnh PNG 2.097.153 byte (vượt 2 MB) bị từ chối
- **Story/AC**: US-901-AC3
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new005@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `qa.new005@example.com`; ảnh AV-04 (`avatar-2097153.png`, 2.097.153 byte, lớn hơn 2 MB theo cả hai cách hiểu của Q-04).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email và PW_VALID, chọn AV-04 | Form nhận file hoặc báo lỗi ngay; cả hai đều chấp nhận được ở bước này |
| 2 | Bấm "Đăng ký" | Hiện lỗi tại trường ảnh (câu chữ: Chờ Q-03); không chuyển trang; vẫn ở trang Đăng ký |
| 3 | Truy vấn người dùng theo email `qa.new005@example.com` | 0 bản ghi (không tạo tài khoản) |

## Ghi chú
- Q-03 (câu chữ lỗi), Q-01 (bước chuẩn bị).

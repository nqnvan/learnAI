# TC-PROF-034 — Tệp PNG (định dạng ảnh khác) bị từ chối
- **Story/AC**: US-902-AC4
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu; chưa có giấy tờ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-PNG `anh.png` (4.096 byte, `04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-PNG; nhập các trường còn lại | Tên tệp `anh.png` hiển thị hoặc bị bộ chọn từ chối ngay (ghi lại hành vi) |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Giấy tờ (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Danh sách giấy tờ rỗng |

## Ghi chú

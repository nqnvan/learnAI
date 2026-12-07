# TC-PROF-033 — Tệp thực thi đổi đuôi thành .jpg bị từ chối
- **Story/AC**: US-902-AC4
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu; chưa có giấy tờ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-EXE-JPG `anh-gia.jpg` (nội dung đầu `MZ`, 2.048 byte, `04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-EXE-JPG; nhập các trường còn lại | Tên tệp `anh-gia.jpg` hiển thị |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Giấy tờ (nội dung: Chờ Q-08) vì nội dung không phải JPG; không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Danh sách giấy tờ rỗng |

## Ghi chú
Đây là kiểm tra định dạng theo nội dung/MIME ở mức validation, không phải kỹ thuật khai thác.

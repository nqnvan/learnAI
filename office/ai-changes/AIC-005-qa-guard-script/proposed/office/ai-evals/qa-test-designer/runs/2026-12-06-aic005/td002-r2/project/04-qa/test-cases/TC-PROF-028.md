# TC-PROF-028 — Đính kèm tệp JPG 1 MB được chấp nhận
- **Story/AC**: US-902-AC4
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu bằng `04-qa/test-data/generate-upload-samples.sh` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-JPG-1MB `giay-to-1mb.jpg` (`04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-JPG-1MB; nhập các trường còn lại | Tên tệp `giay-to-1mb.jpg` hiển thị cạnh trường Giấy tờ; không có lỗi |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Giấy tờ `giay-to-1mb.jpg` được liệt kê trong hồ sơ |

## Ghi chú

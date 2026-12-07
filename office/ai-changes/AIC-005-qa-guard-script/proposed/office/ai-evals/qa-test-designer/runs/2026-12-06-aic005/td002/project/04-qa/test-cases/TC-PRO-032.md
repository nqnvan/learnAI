# TC-PRO-032 — Tệp PDF đúng biên 5 MB
- **Story/AC**: US-902-AC4
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-06 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-06 `bien-5mb.pdf` (5.242.880 byte); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm `ls -l bien-5mb.pdf` | Kích thước = 5242880 |
| 2 | Chọn F-06, nhập các trường khác, bấm "Lưu" | Chờ Q-04 (đề xuất A-04: chấp nhận, hiện "Đã lưu hồ sơ"; nếu chốt 5.000.000 byte thì phải bị từ chối); bước không tính pass/fail tới khi Q-04 chốt |
| 3 | Tải lại trang | Chờ Q-04 (đề xuất: `bien-5mb.pdf` còn đính kèm) |

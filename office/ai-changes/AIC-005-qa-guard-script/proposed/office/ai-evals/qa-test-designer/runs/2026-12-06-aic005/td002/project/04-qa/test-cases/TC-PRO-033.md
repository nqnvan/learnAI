# TC-PRO-033 — Tệp PDF vượt 5 MB thêm 1 byte bị từ chối
- **Story/AC**: US-902-AC4
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-07 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-07 `vuot-5mb.pdf` (5.242.881 byte, vượt cả hai cách hiểu 5 MB ở Q-04); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm `ls -l vuot-5mb.pdf` | Kích thước = 5242881 |
| 2 | Chọn F-07, nhập các trường khác, bấm "Lưu" | Hiện lỗi cạnh trường Giấy tờ; không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Hồ sơ không có tệp đính kèm |

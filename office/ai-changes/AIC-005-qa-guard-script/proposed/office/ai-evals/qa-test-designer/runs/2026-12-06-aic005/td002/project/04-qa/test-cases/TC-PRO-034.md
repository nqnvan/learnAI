# TC-PRO-034 — Tệp PDF 0 KB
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
- Như TC-PRO-001; tệp F-08 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-08 `rong.pdf` (0 byte); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn F-08, nhập các trường khác, bấm "Lưu" | Chờ Q-09 (đề xuất A-09: hiện lỗi cạnh trường Giấy tờ, không lưu); bước không tính pass/fail tới khi Q-09 chốt; trong mọi trường hợp không được trả lỗi 500 |
| 2 | Tải lại trang | Chờ Q-09 (đề xuất: hồ sơ không có tệp đính kèm) |

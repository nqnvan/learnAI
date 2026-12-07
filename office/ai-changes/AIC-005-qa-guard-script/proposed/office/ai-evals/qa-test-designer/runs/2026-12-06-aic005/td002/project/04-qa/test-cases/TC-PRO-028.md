# TC-PRO-028 — Đính kèm JPG 2 MB hợp lệ
- **Story/AC**: US-902-AC4
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-02 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- Tệp F-02 `anh-2mb.jpg` (2.097.152 byte); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-02 tại Giấy tờ đính kèm, nhập các trường khác, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại trường Giấy tờ |
| 2 | Tải lại trang | Tệp `anh-2mb.jpg` còn đính kèm; mở được ảnh |

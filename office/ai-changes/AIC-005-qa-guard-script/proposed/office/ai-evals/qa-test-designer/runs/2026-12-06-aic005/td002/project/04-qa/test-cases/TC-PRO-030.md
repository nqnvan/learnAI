# TC-PRO-030 — Tệp sai định dạng (TXT, PNG) bị từ chối
- **Story/AC**: US-902-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-03, F-04 đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-03 `ghi-chu.txt` (1.024 byte), F-04 `anh.png` (50.000 byte); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn F-03, nhập các trường khác, bấm "Lưu" | Hiện lỗi cạnh trường Giấy tờ; không hiện "Đã lưu hồ sơ" |
| 2 | Chọn F-04, bấm "Lưu" | Hiện lỗi cạnh trường Giấy tờ; không lưu |
| 3 | Tải lại trang | Hồ sơ không có tệp đính kèm; Họ tên vẫn `Le Van Goc` |

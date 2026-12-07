# TC-PRO-029 — Không đính kèm giấy tờ vẫn lưu được (trường tùy chọn)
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
- Như TC-PRO-001.
## Dữ liệu test
- Không chọn tệp; Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Để trống Giấy tờ đính kèm, nhập các trường khác, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại trường Giấy tờ |
| 2 | Tải lại trang | Họ tên `Le An`; mục Giấy tờ hiển thị chưa có tệp |

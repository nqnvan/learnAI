# TC-PRO-038 — Để trống Mật khẩu hiện tại thì không lưu được
- **Story/AC**: US-902-AC1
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
- Như TC-PRO-001.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu hiện tại: để trống.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email hợp lệ, để trống Mật khẩu hiện tại; bấm "Lưu" | Hiện lỗi cạnh trường Mật khẩu hiện tại (trường bắt buộc để lưu); không hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

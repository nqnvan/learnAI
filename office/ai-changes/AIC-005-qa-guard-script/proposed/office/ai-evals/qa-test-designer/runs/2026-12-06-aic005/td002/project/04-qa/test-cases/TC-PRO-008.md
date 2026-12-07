# TC-PRO-008 — Họ tên chỉ gồm dấu cách thường bị từ chối
- **Story/AC**: US-902-AC2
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
- Họ tên: 5 dấu cách thường (`\u{0020}` lặp 5 lần). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập 5 dấu cách vào Họ tên, nhập Email, Mật khẩu; bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

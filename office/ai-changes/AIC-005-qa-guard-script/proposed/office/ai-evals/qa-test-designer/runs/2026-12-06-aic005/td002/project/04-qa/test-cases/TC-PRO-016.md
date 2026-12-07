# TC-PRO-016 — Họ tên chứa emoji và emoji ghép ZWJ bị từ chối, không vỡ ký tự
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- U-05 `An \u{1F600}` và U-06 `An \u{1F468}\u{200D}\u{1F469}\u{200D}\u{1F467}` trong `04-qa/test-data/unicode-strings.md` (giải escape khi nhập). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-05, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên (emoji ngoài tập cho phép); không lưu |
| 2 | Nhập U-06, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không lưu; không lỗi 500 |
| 3 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

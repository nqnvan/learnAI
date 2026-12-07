# TC-PRO-017 — Họ tên chữ phải-sang-trái, ký tự điều khiển hướng RLO và chữ CJK bị từ chối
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
- U-07 `\u{0645}\u{0631}\u{062D}\u{0628}\u{0627}`, U-08 `An\u{202E}Binh`, U-09 `\u{4E2D}\u{6587}` trong `04-qa/test-data/unicode-strings.md` (giải escape khi nhập). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-07, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên (không phải chữ tiếng Việt); không lưu |
| 2 | Nhập U-08 (chứa RLO), bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không lưu (không đảo thứ tự hiển thị trang) |
| 3 | Nhập U-09, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không lưu |
| 4 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

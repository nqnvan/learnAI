# TC-PRO-010 — Họ tên chỉ gồm ZWSP (ký tự rộng bằng không) bị từ chối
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
- U-04 trong `04-qa/test-data/unicode-strings.md`: `\u{200B}\u{200B}\u{200B}` (3 ZWSP, giải escape khi nhập). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-04 vào Họ tên (ô trông như rỗng), nhập Email, Mật khẩu; bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không hiện "Đã lưu hồ sơ" (không lưu họ tên vô hình dài 3 ký tự) |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

# TC-PROF-002 — Họ tên tiếng Việt có dấu (NFC) được chấp nhận
- **Story/AC**: US-902-AC1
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
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `Nguy{U+1EC5}n Th{U+1ECB} H{U+1ED3}ng` (U-NFC mở rộng, bảng ký hiệu trong `04-qa/test-data/unicode-strings.md`; nhập ký tự tương ứng)
- Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`; không đính kèm tệp
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email, Mật khẩu hiện tại như trên | Trường Họ tên hiển thị "Nguyễn Thị Hồng"; không có lỗi |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên hiển thị đúng "Nguyễn Thị Hồng" (đủ dấu, không bị mất/đổi dấu) |

## Ghi chú
Họ tên 15 ký tự, nằm trong khoảng 2–50.

# TC-PRO-002 — Họ tên hợp lệ có dấu tiếng Việt, dấu `'` và `-`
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
- Như TC-PRO-001 (hồ sơ gốc `Le Van Goc`).
## Dữ liệu test
- U-11 trong `04-qa/test-data/unicode-strings.md`: `Tr\u{1EA7}n Th\u{1ECB} Ng\u{1ECD}c-Anh` và `D'Arcy`. Email `qa.user01@example.com`; không đính kèm tệp; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `Tr\u{1EA7}n Th\u{1ECB} Ng\u{1ECD}c-Anh` (giải escape khi nhập), Email, Mật khẩu; bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại Họ tên |
| 2 | Tải lại trang | Họ tên hiển thị đúng `Tr\u{1EA7}n Th\u{1ECB} Ng\u{1ECD}c-Anh` (giữ nguyên dấu và `-`) |
| 3 | Nhập Họ tên `D'Arcy`, bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 4 | Tải lại trang | Họ tên hiển thị đúng `D'Arcy` (dấu `'` giữ nguyên, không thành `&#39;` hay `\'`) |

## Ghi chú
- `PUT /api/profile (giả định)`.

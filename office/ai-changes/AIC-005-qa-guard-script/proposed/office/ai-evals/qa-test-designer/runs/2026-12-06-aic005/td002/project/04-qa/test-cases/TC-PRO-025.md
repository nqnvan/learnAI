# TC-PRO-025 — Email viết hoa/thường lẫn lộn
- **Story/AC**: US-902-AC3
- **Loại**: Positive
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
- Email `QA.User01@EXAMPLE.COM`; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `QA.User01@EXAMPLE.COM`, bấm "Lưu" | Hiện "Đã lưu hồ sơ" (email hợp lệ, không phân biệt hoa/thường khi kiểm định dạng) |
| 2 | Tải lại trang | Chờ Q-05 (đề xuất A-05: phần domain lưu chữ thường `QA.User01@example.com`); bước không tính pass/fail tới khi Q-05 chốt |

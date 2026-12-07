# TC-PRO-026 — Email có khoảng trắng đầu/cuối
- **Story/AC**: US-902-AC3
- **Loại**: Boundary
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- Email = 2 dấu cách + `qa.user01@example.com` + 2 dấu cách; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email có 2 dấu cách đầu và cuối, bấm "Lưu" | Chờ Q-05 (đề xuất A-05: trim rồi chấp nhận, hiện "Đã lưu hồ sơ"); bước không tính pass/fail tới khi Q-05 chốt |
| 2 | Tải lại trang | Chờ Q-05 (đề xuất: Email lưu `qa.user01@example.com`, không còn dấu cách) |

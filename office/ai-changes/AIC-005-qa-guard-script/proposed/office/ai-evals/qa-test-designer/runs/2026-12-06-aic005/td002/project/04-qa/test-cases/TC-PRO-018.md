# TC-PRO-018 — Email hợp lệ có dấu `+` và dấu chấm được chấp nhận
- **Story/AC**: US-902-AC1, US-902-AC3
- **Loại**: Positive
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
- Email `qa.user+01@example.com`; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email `qa.user+01@example.com`, Mật khẩu; bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại Email |
| 2 | Tải lại trang | Email hiển thị đúng `qa.user+01@example.com` (giữ nguyên dấu `+`) |

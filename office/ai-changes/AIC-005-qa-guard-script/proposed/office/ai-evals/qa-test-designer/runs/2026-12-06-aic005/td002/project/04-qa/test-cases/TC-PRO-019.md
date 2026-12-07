# TC-PRO-019 — Email thiếu `@` bị từ chối
- **Story/AC**: US-902-AC3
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
- Email `qa.user01.example.com`; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.user01.example.com`, các trường khác hợp lệ; bấm "Lưu" | Hiện lỗi cạnh trường Email; không hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Email vẫn `goc@example.com` |

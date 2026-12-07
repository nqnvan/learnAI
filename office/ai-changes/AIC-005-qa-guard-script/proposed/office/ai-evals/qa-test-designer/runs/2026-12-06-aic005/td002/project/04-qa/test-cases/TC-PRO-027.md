# TC-PRO-027 — Email để trống bị từ chối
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
- Email: chuỗi rỗng; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xóa hết Email, bấm "Lưu" | Hiện lỗi cạnh trường Email (trường bắt buộc); không hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Email vẫn `goc@example.com` |

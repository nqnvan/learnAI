# TC-PRO-020 — Email thiếu domain hoặc thiếu TLD bị từ chối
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
- Giá trị 1 `qa@`; giá trị 2 `qa@example`; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa@`, bấm "Lưu" | Hiện lỗi cạnh trường Email; không lưu |
| 2 | Nhập Email `qa@example`, bấm "Lưu" | Hiện lỗi cạnh trường Email; không lưu |
| 3 | Tải lại trang | Email vẫn `goc@example.com` |

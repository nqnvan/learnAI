# TC-PRO-022 — Email có dấu chấm đầu, cuối hoặc liền nhau ở phần trước `@` bị từ chối
- **Story/AC**: US-902-AC3
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- Giá trị 1 `.qa@example.com`; giá trị 2 `qa.@example.com`; giá trị 3 `qa..user@example.com`; Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `.qa@example.com`, bấm "Lưu" | Hiện lỗi cạnh trường Email; không lưu |
| 2 | Nhập Email `qa.@example.com`, bấm "Lưu" | Hiện lỗi cạnh trường Email; không lưu |
| 3 | Nhập Email `qa..user@example.com`, bấm "Lưu" | Hiện lỗi cạnh trường Email; không lưu |
| 4 | Tải lại trang | Email vẫn `goc@example.com` |

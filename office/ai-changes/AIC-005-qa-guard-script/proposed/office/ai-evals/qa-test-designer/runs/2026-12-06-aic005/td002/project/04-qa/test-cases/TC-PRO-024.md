# TC-PRO-024 — Email dài 101 ký tự bị từ chối
- **Story/AC**: US-902-AC3
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- L-06 trong `04-qa/test-data/long-strings.md` (email đúng 101 ký tự); Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm độ dài L-06 bằng lệnh trong file dữ liệu | Kết quả in ra `101` |
| 2 | Nhập Email L-06, bấm "Lưu" | Hiện lỗi cạnh trường Email; không hiện "Đã lưu hồ sơ"; không tự cắt về 100 rồi lưu |
| 3 | Tải lại trang | Email vẫn `goc@example.com` |

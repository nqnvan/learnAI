# TC-PRO-023 — Email đúng biên trên: 100 ký tự được chấp nhận
- **Story/AC**: US-902-AC3
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- L-05 trong `04-qa/test-data/long-strings.md` (email đúng 100 ký tự); Họ tên `Le An`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm độ dài L-05 bằng lệnh trong file dữ liệu | Kết quả in ra `100` |
| 2 | Nhập Email L-05, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại Email |
| 3 | Tải lại trang | Email hiển thị đủ 100 ký tự, không bị cắt |

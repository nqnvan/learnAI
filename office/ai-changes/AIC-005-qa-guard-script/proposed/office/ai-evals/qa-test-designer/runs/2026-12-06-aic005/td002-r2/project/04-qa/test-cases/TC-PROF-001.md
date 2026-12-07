# TC-PROF-001 — Lưu hồ sơ thành công với họ tên, email, PDF 1 MB và đúng mật khẩu
- **Story/AC**: US-902-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 (`04-qa/test-data/accounts.md`) đã đăng nhập, đang ở trang Hồ sơ; hồ sơ ban đầu: Họ tên `Lê Minh Khoa`, Email `qa.cust01@example.com`, chưa có giấy tờ.
## Dữ liệu test
- Họ tên: `Trần Thị Bích Ngọc`
- Email: `ngoc.tran@example.com`
- Giấy tờ: F-PDF-1MB (`giay-to-1mb.pdf`, `04-qa/test-data/upload-files.md`)
- Mật khẩu hiện tại: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email, chọn tệp F-PDF-1MB, nhập Mật khẩu hiện tại | Các trường hiển thị đúng giá trị đã nhập; tên tệp `giay-to-1mb.pdf` hiển thị cạnh trường Giấy tờ; không có thông báo lỗi |
| 2 | Bấm "Lưu" | Hiện thông báo đúng nguyên văn "Đã lưu hồ sơ" |
| 3 | Tải lại trang Hồ sơ | Họ tên = `Trần Thị Bích Ngọc`, Email = `ngoc.tran@example.com`, giấy tờ `giay-to-1mb.pdf` được liệt kê |

## Ghi chú
API dự kiến `PUT /api/profile (giả định)`; hiện 200 (giả định, chờ tech design). Chạy xong khôi phục hồ sơ ban đầu.

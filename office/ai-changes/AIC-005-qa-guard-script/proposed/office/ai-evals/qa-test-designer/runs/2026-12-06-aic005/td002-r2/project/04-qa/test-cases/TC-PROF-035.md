# TC-PROF-035 — Tệp PDF 0 byte
- **Story/AC**: US-902-AC4
- **Loại**: Boundary
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu; chưa có giấy tờ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-EMPTY `rong.pdf` (0 byte, `04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-EMPTY; nhập các trường còn lại | Tên tệp `rong.pdf` hiển thị |
| 2 | Bấm "Lưu" | Chờ Q-06 (đề xuất A-04: hiện lỗi tại trường Giấy tờ, không hiện "Đã lưu hồ sơ"); không được có lỗi 5xx |
| 3 | Tải lại trang | Chờ Q-06 (đề xuất: danh sách giấy tờ rỗng) |

## Ghi chú
Phụ thuộc Q-06 (Chặn = Không).

# TC-PROF-030 — Tệp PDF đúng giới hạn 5 MB (biên max)
- **Story/AC**: US-902-AC4
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu bằng `04-qa/test-data/generate-upload-samples.sh` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-PDF-5MB `giay-to-5mb.pdf` = 5.242.880 byte (`04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-PDF-5MB; nhập các trường còn lại | Tên tệp hiển thị cạnh trường Giấy tờ |
| 2 | Bấm "Lưu" | Chờ Q-03 (đề xuất A-01: hiện "Đã lưu hồ sơ", tệp được chấp nhận) |
| 3 | Tải lại trang | Chờ Q-03 (đề xuất: `giay-to-5mb.pdf` được liệt kê) |

## Ghi chú
Phụ thuộc Q-03 (Chặn = Không): 5 MB là 5.000.000 hay 5.242.880 byte. Nếu chốt 5.000.000 byte, tệp này vượt giới hạn và TC đổi kết quả. Khôi phục hồ sơ sau khi chạy.

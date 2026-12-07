# TC-PROF-031 — Tệp PDF vượt giới hạn 5 MB thêm 1 byte (max+1)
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; đã sinh tệp mẫu; chưa có giấy tờ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tệp: F-PDF-5MB1 `giay-to-5mb-plus1.pdf` = 5.242.881 byte (`04-qa/test-data/upload-files.md`); Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn tệp F-PDF-5MB1; nhập các trường còn lại | Tên tệp hiển thị cạnh trường Giấy tờ |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Giấy tờ (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ". Mốc 5.242.881 byte là vượt giới hạn: Chờ Q-03 (đề xuất A-01) |
| 3 | Tải lại trang | Danh sách giấy tờ rỗng; Họ tên, Email không đổi |

## Ghi chú
Phụ thuộc Q-03 (Chặn = Không). Với A-01, tệp 5.000.001 byte thì được chấp nhận; nếu chốt 5.000.000 byte thì dữ liệu cần đổi.

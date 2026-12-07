# TC-SUP-005 — Độ dài, Unicode và XSS ở Supplier Code/Name
- **Story/AC**: US-01 AC-01-06 (phần email/phone không áp dụng — UI không có trường, O-23)
- **Loại**: Boundary / Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đăng nhập admin, ở Suppliers.
## Dữ liệu test
`04-qa/test-data/long-strings.md`: LS-03, LS-04, LS-09. `04-qa/test-data/unicode-strings.md`: UC-01, UC-04, XS-01. Merchant M2; Code lần lượt `QA-AUTO-SUP-B1`..`B5`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Name = LS-03 (100), lưu | Chờ Q-26 (đề xuất: lưu được, hiển thị đủ 100 ký tự, bảng không vỡ) |
| 2 | Name = LS-04 (101) | Chờ Q-26 (đề xuất: báo lỗi độ dài). Không được lỗi 500 hoặc bị cắt âm thầm |
| 3 | Code = LS-09 (101), Name `QA-AUTO code dài` | Chờ Q-26; không lỗi 500, không cắt âm thầm |
| 4 | Name = UC-01, rồi UC-04 | Lưu và hiển thị nguyên vẹn (UC-01: ghi nhận có trim NBSP không) |
| 5 | ~~Name = XS-01~~ — **Blocked (Q-03)** (qa-lead 2026-12-06): lưu payload XSS vĩnh viễn trên UAT dùng chung (supplier không xóa được) là kiểm thử bảo mật chủ động, chưa có `04-qa/security/scope.md` | Không chạy |
| 6 | Tắt Active mọi supplier vừa tạo trong TC này | Status Inactive |

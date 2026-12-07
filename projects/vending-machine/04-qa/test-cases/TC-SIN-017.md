# TC-SIN-017 — Description quá dài và chứa HTML/script
- **Story/AC**: US-02 AC-02-17
- **Loại**: Boundary / Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X.
## Dữ liệu test
LS-07, LS-08 (`04-qa/test-data/long-strings.md`); XS-01, XS-02 (`04-qa/test-data/unicode-strings.md`). Purchase In M2, Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Description = LS-07, Submit | Chờ Q-27 (đề xuất: tạo được) |
| 2 | Description = LS-08 | Chờ Q-27 (đề xuất: lỗi độ dài); không lỗi 500 |
| 3 | ~~Description = XS-01, Submit; rồi XS-02~~ — **Blocked (Q-03)** (qa-lead 2026-12-06): payload XSS lưu vĩnh viễn trên phiếu Completed (không xóa được) = security test chủ động, chưa có scope | Không chạy |
| 4 | Xem danh sách, chi tiết, Stock History của phiếu bước 1 | Chuỗi LS-07 hiển thị đủ, không vỡ bảng |

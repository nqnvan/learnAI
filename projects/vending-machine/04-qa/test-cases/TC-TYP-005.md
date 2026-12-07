# TC-TYP-005 — Tên type chứa HTML/script không được thực thi
- **Story/AC**: US-04 AC-04-07
- **Loại**: Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-03)** — qa-lead 2026-12-06: payload XSS lưu vĩnh viễn (type không xóa được) trên UAT dùng chung = security test chủ động; chờ ủy quyền và `04-qa/security/scope.md`

## Điều kiện tiên quyết
Merchant M2. Chỉ kiểm hiển thị trên dữ liệu QA-AUTO của merchant được phép (không phải pentest).
## Dữ liệu test
`04-qa/test-data/unicode-strings.md`: XS-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In Add, M2, Create type tên XS-01 | Bị từ chối hoặc lưu dạng văn bản; không có alert |
| 2 | (nếu lưu) mở dropdown Type, tạo Purchase-type này với ITM-X Loose 1, Desc `QA-AUTO-XSS type` | Dropdown và phiếu hiện nguyên văn; không alert |
| 3 | Xem danh sách Stock In, bộ lọc Type, Stock History ITM-X | Hiện nguyên văn; không alert ở bất kỳ màn nào |

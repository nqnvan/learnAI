# TC-SIN-014 — Receipt Date tương lai; Date/Time để trống
- **Story/AC**: US-02 AC-02-13, AC-02-12
- **Loại**: Negative / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Ghi tồn ITM-X = T.
## Dữ liệu test
Purchase In M2, Desc `QA-AUTO-ngày không hợp lệ`, ITM-X Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xóa Date, Submit | Lỗi bắt buộc; không tạo |
| 2 | Xóa Time, Submit | Lỗi bắt buộc; không tạo |
| 3 | Date = 2026-12-07, Submit | Chờ Q-25 (đề xuất A-25: lỗi ngày tương lai). Nếu tạo được: ghi số phiếu, số sinh ra và vị trí trong Stock History; ITM-X = T + 1 |
| 4 | Kiểm tồn ITM-X | = T (+1 chỉ khi bước 3 tạo được) |

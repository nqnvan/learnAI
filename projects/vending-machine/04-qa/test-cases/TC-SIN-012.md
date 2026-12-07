# TC-SIN-012 — Submit phiếu nhập không có item
- **Story/AC**: US-02 AC-02-10; US-03 AC-03-12
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Stock In Add; ghi tổng số phiếu M2 = N.
## Dữ liệu test
M2, Purchase In, Date hôm nay, Desc `QA-AUTO-không item`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Điền header, Submit | `Please add at least 1 item to submit.` |
| 2 | Add ITM-X Loose 1, xóa dòng, Submit | Cùng thông báo |
| 3 | Danh sách Stock In M2 | Tổng vẫn = N |

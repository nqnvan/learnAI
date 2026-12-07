# TC-SCOPE-001 — Admin thấy dữ liệu kho mọi merchant
- **Story/AC**: US-14 AC-14-01
- **Loại**: Positive / Security (phạm vi)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau TC-SCOPE-002)

## Điều kiện tiên quyết
Dữ liệu M1, M2 đã tạo.
## Dữ liệu test
M1, M2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In, không lọc merchant, Batch No. `QA-AUTO-INV-C001` | **2** phiếu: một M1 (48/40), một M2 (ITM-C) |
| 2 | Stock Out, không lọc | Thấy phiếu cả M1 và M2 |
| 3 | Suppliers, Name `QA-AUTO Phân phối` | 2 dòng (M1, M2) |
| 4 | Bộ lọc Merchant / Merchant Group | Liệt kê được cả M1, M2 và group của chúng |

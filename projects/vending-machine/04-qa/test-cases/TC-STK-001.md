# TC-STK-001 — Baseline dữ liệu sạch trước chuỗi đối soát
- **Story/AC**: US-10 AC-10-01; US-11 AC-11-01
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: cuối ST-00 (trước ST-01)

## Điều kiện tiên quyết
TC-ITM-001 đạt.
## Dữ liệu test
ITM-C, ITM-A, ITM-S.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Item Management M2 | 3 item Warehouse Stock **0**, không batch |
| 2 | Stock History từng item | 0 dòng; đủ cột Date, Type, Quantity, Receipt #, Supplier, Performed By, Collected By |
| 3 | Stock In và Stock Out, lọc Item từng item | 0 phiếu |

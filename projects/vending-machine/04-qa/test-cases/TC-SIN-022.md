# TC-SIN-022 — Bộ lọc danh sách Stock In (đơn lẻ và kết hợp)
- **Story/AC**: US-05 AC-05-01, AC-05-02, AC-05-04, AC-05-05, AC-05-10
- **Loại**: Positive / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy sau ST-14)

## Điều kiện tiên quyết
IN-01..IN-05, RT-01 (Completed), RT-02 (Cancelled) đã có.
## Dữ liệu test
M2; ITM-C, ITM-S; SUP-CC.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Merchant M2 + Batch No. `QA-AUTO-INV-C00` | Đúng **2** phiếu: C001, C002 (không có phiếu M1) |
| 2 | Thêm Supplier = `coca cola` | Vẫn 2 phiếu |
| 3 | Merchant M2 + Item ITM-C | **4** phiếu: IN-01, IN-04, RT-01, RT-02 (cộng thêm phiếu ITM-C nào do TC khác tạo — không được có) |
| 4 | Item ITM-C + Status Cancelled | Chỉ RT-02; không có nút Approve/Cancel |
| 5 | Item ITM-C + Type Operator Return | RT-01, RT-02 (số `RET-...`) |
| 6 | Item ITM-S | Chỉ IN-02 |
| 7 | Batch No. `QA-AUTO-KHONG-CO` | Trạng thái rỗng, không lỗi |
| 8 | Xóa bộ lọc | Danh sách đầy đủ, có cả `SI-` và `RET-`; đủ cột Batch No., Receipt Date, Merchant, Merchant Group, Supplier, Performed By, Type, Items, Status, Action; 20 dòng/trang |

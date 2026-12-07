# TC-SCOPE-002 — Cô lập dữ liệu giữa merchant-demo-1 và merchant-demo-2; trùng số phiếu khác merchant (O-07)
- **Story/AC**: US-02 AC-02-07; US-03 AC-03-01; US-14 AC-14-06; US-11 AC-11-01
- **Loại**: Positive / Security (phạm vi)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-05b, ST-29

## Điều kiện tiên quyết
SUP-N1, ITM-C1 đã tạo; IN-01 (M2) đã tạo.
## Dữ liệu test
DS IN-M1, OUT-M1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo IN-M1: No. `QA-AUTO-INV-C001` trên M1, ITM-C1 Carton 2, UPC 24, Exp 2027-03-31 | **Thành công** (trùng số khác merchant [A-13]); ITM-C1 = **48** |
| 2 | ITM-C (M2) | Không đổi so với trước bước 1 (342 nếu ở ST-05b) |
| 3 | Add Item Stock In M1, tìm `QA-AUTO` | Chỉ item M1; Supplier có SUP-N1, `coca`, `aquafina`; không có `coca cola`, `pepsi` |
| 4 | Type Stock In/Out M1 | Không có TY-IN / TY-OUT của M2 |
| 5 | OUT-M1: Withdraw 8, Operator OP-M1, Approve | ITM-C1 = **40** |
| 6 | Stock History ITM-C1 | Đúng **2** dòng (+48, −8); không dòng nào của M2 |
| 7 | Stock History ITM-C (M2) | Không có dòng +48 / −8 |
| 8 | Lọc Stock In Merchant M2 + No. `QA-AUTO-INV-C001` | Chỉ phiếu M2 (ITM-C) |

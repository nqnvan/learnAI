# TC-SOUT-006 — Approve phiếu Withdraw: trừ đúng batch, ghi ledger (OUT-01)
- **Story/AC**: US-09 AC-09-04, AC-09-03; US-10 AC-10-04; US-11 AC-11-05
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-07

## Điều kiện tiên quyết
OUT-01 Pending; ITM-C 342.
## Dữ liệu test
OUT-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở chi tiết OUT-01 | ITM-C 60, batch `QA-AUTO-INV-C002`, Operator demo01 |
| 2 | Approve, xác nhận | Status **Completed**; hết nút Approve/Cancel |
| 3 | Item Management ITM-C | Stock **282**; C1 **246**, C2 **36** |
| 4 | Stock History ITM-C | 1 dòng mới: Withdraw, **60** (dấu âm [A-25]), Receipt # = số OUT-01, Supplier trống, Collected By **demo01**, Performed By = user tạo [A-15] |
| 5 | Chi tiết OUT-01 | Ghi nhận có người/thời điểm Approve không [A-15] |
| 6 | Danh sách Stock In, IN-04 | ITM-C Remaining **36** |

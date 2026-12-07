# TC-TYP-006 — Stock History ghi đúng tên type tùy biến và đúng chiều tác động
- **Story/AC**: US-04 AC-04-10; US-11 AC-11-02; US-09 AC-09-07
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy sau ST-24)

## Điều kiện tiên quyết
IN-05 và OUT-07 (Approve) đã xong.
## Dữ liệu test
ITM-A; DS mục 5.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock History ITM-A | 4 dòng: Purchase In +60; `QA-AUTO Điều chuyển nội bộ` +24; Withdraw −60; `QA-AUTO Điều chuyển nội bộ` −6 [dấu theo A-25] |
| 2 | So dòng +24 với phiếu IN-05 | Receipt # = số tự sinh của IN-05; Supplier trống |
| 3 | So dòng −6 với phiếu OUT-07 | Receipt # = số OUT-07; Collected By = demo01 |
| 4 | Warehouse Stock ITM-A | 18 (IN cộng, OUT trừ) |
| 5 | Hai type cùng tên khác chiều có phân biệt được trên Stock History không | Phân biệt được nhờ dấu Quantity hoặc Receipt # (SI/SO) |

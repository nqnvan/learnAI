# TC-SLOT-001 — Withdraw Approve không tự đổi slot máy (chỉ xem)
- **Story/AC**: US-16 AC-16-02
- **Loại**: Positive (hồi quy)
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc, **không Save, không Reset** (N/A nếu M2 không có máy) · Chuỗi: trước ST-06 và sau ST-07

## Điều kiện tiên quyết
M2 có ít nhất 1 máy.
## Dữ liệu test
OUT-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trước ST-07: Setting Slots 1 máy M2, chụp Capacity, Sold Quantity, Stock Sync Status | — |
| 2 | Sau ST-07: mở lại | [A-19, chờ Q-19] Không đổi (trừ giao dịch bán phát sinh — đối chiếu Analytic Transactions) |

# TC-SOUT-016 — Withdraw lô còn hạn trong item có lô hết hạn (OUT-04)
- **Story/AC**: US-09 AC-09-04; US-08 AC-08-02
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-17, ST-18

## Điều kiện tiên quyết
ITM-S 162 (Sn-a 102, Sn-b 60).
## Dữ liệu test
OUT-04: Withdraw, demo01, ITM-S 30 từ Sn-b, Desc `QA-AUTO-Châm máy VM-B`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo OUT-04 | Pending; ITM-S 162 |
| 2 | Approve | Completed |
| 3 | Item Management ITM-S | **132**: Sn-a **102**, Sn-b **30** (trừ đúng lô chọn dù cùng Batch No.) |
| 4 | Stock History ITM-S | Withdraw **30** (âm), Collected By demo01 |

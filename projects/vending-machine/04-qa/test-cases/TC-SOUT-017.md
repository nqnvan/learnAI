# TC-SOUT-017 — Withdraw đúng bằng toàn bộ Remaining của một lô (OUT-06)
- **Story/AC**: US-08 AC-08-08, AC-08-14; US-10 AC-10-06
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-21, ST-22

## Điều kiện tiên quyết
ITM-A 84 (A1 60, A2 24).
## Dữ liệu test
OUT-06: Withdraw, demo01, ITM-A 60 từ A1, Desc `QA-AUTO-Châm máy VM-C`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Phân bổ A1 = 60, Add, Submit | Được chấp nhận (biên = avail); Pending |
| 2 | Approve | Completed |
| 3 | Item Management ITM-A | **24**: A1 Rem **0** (ẩn hoặc hiện 0 — ghi nhận), A2 **24**; không số âm |
| 4 | Stock Out Add (không Submit), Batch Selection ITM-A | Chỉ A2 avail **24** (A1 không chọn được) |
| 5 | Stock History ITM-A | Withdraw **60** (âm) |

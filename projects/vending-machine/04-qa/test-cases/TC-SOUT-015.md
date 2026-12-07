# TC-SOUT-015 — Phân bổ vượt tồn của một lô (biên avail = 2) và xuất nốt lô (OUT-09)
- **Story/AC**: US-08 AC-08-08
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-20b (bước 1-3), ST-27, ST-28 (bước 4-6)

## Điều kiện tiên quyết
Bước 1-3: ITM-S = 32 (Sn-a 2, Sn-b 30). Bước 4: ITM-S = 27 (Sn-a 2, Sn-b 25).
## Dữ liệu test
OUT-09: Write Off, demo01, ITM-S 2 từ Sn-a, Desc `QA-AUTO-Hủy nốt 2 gói hết hạn`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Write Off ITM-S, Required 3, Sn-a = 3 (tổng item 32 vẫn đủ) | Lỗi tại dòng Sn-a; không Add được |
| 2 | Sn-a = 2 | Hợp lệ (không Submit) |
| 3 | Rời form | ITM-S 32 |
| 4 | (sau ST-26) Tạo OUT-09 | Pending |
| 5 | Approve | Completed; ITM-S **25**: Sn-a **0** (ẩn hoặc Rem 0), Sn-b **25** |
| 6 | Stock Out Add (không Submit), Batch Selection ITM-S | Sn-a không còn hoặc avail 0, không chọn được |

# TC-SOUT-009 — Write Off hàng hư hỏng và Approve (OUT-03)
- **Story/AC**: US-09 AC-09-06; US-07 AC-07-07
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-15, ST-16

## Điều kiện tiên quyết
CP2: ITM-C = 297 (hoặc 302 nếu W=0, hoặc giá trị thật = T sau ST-14); C1 246.
## Dữ liệu test
OUT-03: Write Off, demo01, ITM-C 6 từ C1, Desc `QA-AUTO-Hỏng do móp thùng khi vận chuyển`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo OUT-03 | Pending; ITM-C = T |
| 2 | Approve | Completed |
| 3 | Item Management ITM-C | Stock **T − 6** (đề xuất Q-10: **291**; W=0: 296); C1 **240** (pass/fail ngay: C1 giảm đúng 6); C2 36 (hoặc 51 nếu RT-01 đã gộp vào C2 — Chờ Q-10b) |
| 4 | Stock History ITM-C | Dòng Write Off **6** (âm [A-25]), Receipt # = số OUT-03; ghi Collected By (đề xuất: demo01) |

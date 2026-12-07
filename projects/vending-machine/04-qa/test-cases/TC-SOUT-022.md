# TC-SOUT-022 — Thêm cùng item hai lần trên một phiếu xuất
- **Story/AC**: US-08 AC-08-12
- **Loại**: Boundary / Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X avail T ≥ 2.
## Dữ liệu test
Dòng 1: ITM-X Required T; dòng 2: ITM-X Required 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add dòng 1 | OK |
| 2 | Add lại ITM-X, Required 1 | [A-27] Gộp/báo trùng/avail = 0; tổng phân bổ không vượt T |
| 3 | Nếu thêm được: Submit (Desc `QA-AUTO-item lặp`) | Bị chặn vì tổng T+1 > tồn. Nếu tạo được: ghi bug, Cancel; tồn = T |

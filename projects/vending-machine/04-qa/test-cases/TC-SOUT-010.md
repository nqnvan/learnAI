# TC-SOUT-010 — Write Off lô đã hết hạn (OUT-05)
- **Story/AC**: US-07 AC-07-09; US-08 AC-08-06; US-09 AC-09-06
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-19, ST-20

## Điều kiện tiên quyết
ITM-S = 132 (Sn-a 102 Exp 2026-12-04, Sn-b 30).
## Dữ liệu test
OUT-05: Write Off, demo01, ITM-S 100 từ Sn-a, Desc `QA-AUTO-Hủy snack hết hạn 2026-12-04`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add Item ITM-S, Batch Selection | Sn-a **chọn được**, avail **102**; Sn-b 30. Ghi nhận có nhãn Expired và Sn-a đứng đầu không [A-11, chờ Q-11] |
| 2 | Phân bổ Sn-a 100, Submit | Pending; ITM-S 132 |
| 3 | Approve | Completed |
| 4 | Item Management ITM-S | Stock **32**: Sn-a **2**, Sn-b **30** |
| 5 | Stock History ITM-S | Write Off **100** (âm), Receipt # số OUT-05 |

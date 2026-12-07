# TC-SIN-004 — Một phiếu có 2 dòng cùng item, khác hạn dùng (IN-02)
- **Story/AC**: US-03 AC-03-11, AC-03-02, AC-03-13; US-02 AC-02-11
- **Loại**: Positive / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-02

## Điều kiện tiên quyết
SUP-N (TC-SUP-001) và ITM-S tồn 0.
## Dữ liệu test
DS IN-02: 2026-11-30 10:00, Supplier SUP-N, No. `QA-AUTO-INV-L001`, Desc `QA-AUTO-Nhập snack 2 hạn khác nhau`. Dòng 1: ITM-S 1.10, Carton 3, UPC 30, Loose 12, Exp 2026-12-04. Dòng 2: ITM-S 1.10, 2, 30, 0, Exp 2027-01-31.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm dòng 1 | Total **102** |
| 2 | Thêm dòng 2 (cùng ITM-S, hạn khác) | Total **60**; bảng có 2 dòng riêng, không bị gộp (nếu gộp/báo trùng → ghi nhận, chờ Q-27) |
| 3 | Submit | Completed |
| 4 | Item Management ITM-S | Warehouse Stock **162**; 2 batch cùng No. `QA-AUTO-INV-L001`: Rem **102** (Exp 2026-12-04), Rem **60** (Exp 2027-01-31) |
| 5 | Stock History ITM-S | 2 dòng Purchase In **+102**, **+60**, Supplier SUP-N (nếu gộp 1 dòng +162 → ghi nhận) |

## Ghi chú
Exp 2026-12-04 > Receipt Date 2026-11-30 nên hợp lệ khi nhập, nhưng đã hết hạn tại ngày chạy 2026-12-06 (cố ý, dùng cho ST-19). Nếu form từ chối vì Expiry < hôm nay → ghi nhận, đổi sang 2026-12-07.

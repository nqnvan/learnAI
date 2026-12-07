# TC-RET-002 — Approve phiếu RET có Write Off: tồn, batch, ledger (RT-01)
- **Story/AC**: US-06 AC-06-03, AC-06-10; US-11 AC-11-07
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Không (chờ Q-10)
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — **thu số liệu, kỳ vọng số lượng Chờ Q-10** · Chuỗi: ST-14

## Điều kiện tiên quyết
RT-01 Pending; RT-02 đã Cancel; ITM-C = 282; đã chụp Stock History ITM-C.
## Dữ liệu test
RT-01: R = 20, W = 5.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Danh sách Stock In, RT-01, Approve | Có hộp xác nhận (ghi nhận nội dung) |
| 2 | Xác nhận | Status **Completed**; nút Approve/Cancel biến mất |
| 3 | Item Management ITM-C | Chờ Q-10 (đề xuất: **297** = 282 + 20 − 5). Giá trị thay thế cần ghi: 302 (W không trừ), 292, khác. Nếu form không có W: 302 |
| 4 | Danh sách batch ITM-C | Chờ Q-10 (đề xuất: batch mới số RET, Rem **15**, Exp 2026-12-13; C1 246, C2 36). Ghi: cộng batch mới hay trả về C2; Exp lấy từ đâu |
| 5 | Stock History ITM-C | Chờ Q-10 (đề xuất: Operator Return **+20** và Write Off **−5**, hoặc 1 dòng +15). Ghi nguyên văn Type, Quantity, dấu, Receipt #, Performed By, Collected By |
| 6 | Tính Σ ledger so với Warehouse Stock và Σ Rem | Bất biến bắt buộc (tính pass/fail, BR-13): Warehouse Stock = Σ Rem. Σ ledger = Warehouse Stock — kết luận sau Q-10; lệch thì ghi nghi vấn High |

## Ghi chú
Chuyển số liệu sang TC-STK-003 và TC-STK-005.

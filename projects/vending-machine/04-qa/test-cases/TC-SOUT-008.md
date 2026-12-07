# TC-SOUT-008 — Cancel phiếu xuất Pending: tồn không đổi, giải phóng giữ chỗ (OUT-02)
- **Story/AC**: US-09 AC-09-05; US-08 AC-08-11; US-10 AC-10-04
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-10

## Điều kiện tiên quyết
OUT-02 Pending.
## Dữ liệu test
OUT-02.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Cancel OUT-02, xác nhận | Status **Cancelled**; hết nút Approve/Cancel |
| 2 | Item Management ITM-C | Stock **282**; C1 **246**, C2 **36** |
| 3 | Stock History ITM-C | Không có dòng hiệu lực −40 — chờ Q-10c (nếu có dòng: ghi cách đánh dấu, số liệu) |
| 4 | Stock Out Add mới (không Submit), Batch Selection ITM-C | C1 avail **246**, tổng **282** |

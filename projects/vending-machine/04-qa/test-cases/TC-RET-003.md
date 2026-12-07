# TC-RET-003 — Cancel phiếu RET Pending không làm đổi tồn (RT-02)
- **Story/AC**: US-06 AC-06-04
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-13

## Điều kiện tiên quyết
RT-02 Pending; ITM-C = 282.
## Dữ liệu test
RT-02 (R = 10).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Cancel trên RT-02, đóng/không xác nhận | Vẫn Pending |
| 2 | Cancel, xác nhận | Status **Cancelled**; hết nút Approve/Cancel |
| 3 | Item Management ITM-C | Stock **282**; C1 246, C2 36; không có batch từ RT-02 |
| 4 | Stock History ITM-C | Không có dòng hiệu lực +10 — chờ Q-10c (nếu có dòng: ghi cách đánh dấu) |
| 5 | Lọc Status Cancelled, Item ITM-C | Thấy RT-02 |

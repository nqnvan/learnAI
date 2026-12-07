# TC-SOUT-007 — Phiếu Pending giữ chỗ: avail phiếu sau bị trừ (OUT-02)
- **Story/AC**: US-08 AC-08-10; US-07 AC-07-08
- **Loại**: Boundary / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-08, ST-09

## Điều kiện tiên quyết
ITM-C 282 (C1 246, C2 36); không phiếu Pending nào chứa ITM-C.
## Dữ liệu test
OUT-02: Withdraw, demo01, ITM-C 40 từ C1, Desc `QA-AUTO-Phiếu xuất tạo nhầm số lượng`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo OUT-02, Submit | Pending |
| 2 | Item Management ITM-C | Stock **282**, C1 246 |
| 3 | Mở Stock Out Add mới, M2, Add Item ITM-C, Batch Selection | [A-16, chờ Q-16] C1 avail **206**, C2 **36**, tổng **242** |
| 4 | Required 207 từ C1 (hoặc tổng 243), bấm Add — **không bấm Submit** dù Add được | [A-16] Bị chặn. Nếu Add được → ghi nhận (liên quan O-12), xóa dòng, rời form |
| 5 | Nếu avail vẫn 246/282 (không giữ chỗ) | Ghi nhận; **không Submit** phiếu ở form này. Rủi ro 2 phiếu Pending cùng lấy một hàng → xem Q-16 |
| 6 | Rời form | Không phiếu mới |

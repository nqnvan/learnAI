# TC-SOUT-027 — Tồn thay đổi giữa chừng: Submit/Approve khi không còn đủ hàng
- **Story/AC**: US-08 AC-08-13; US-09 AC-09-08
- **Loại**: Negative (đồng thời)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X avail T ≥ 2 (sau IN-X), không phiếu Pending nào chứa ITM-X.
## Dữ liệu test
Hai phiếu Withdraw, demo01, ITM-X mỗi phiếu Required = T (lấy hết). Desc `QA-AUTO-tranh chấp A`, `QA-AUTO-tranh chấp B`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tab A và tab B cùng mở Stock Out Add, cùng thêm ITM-X Required T (chưa Submit) | Cả hai thấy avail T |
| 2 | Submit tab A | Pending |
| 3 | Submit tab B (không tải lại) | [A-16, A-30] Server từ chối vì không đủ avail; không tạo phiếu B |
| 4 | Nếu B tạo được: Approve A | Completed; tồn ITM-X = 0 |
| 5 | Approve B | Pass/fail ngay: phải thất bại, B giữ Pending, **tồn không âm**. Thành công hoặc tồn âm → bug Critical |
| 6 | Cancel mọi phiếu còn Pending; nếu tồn ITM-X = 0 → nhập lại Purchase In ITM-X Loose 10, Desc `QA-AUTO-bù tồn sandbox` | ITM-X có tồn cho TC sau |

## Ghi chú
Nếu B bị từ chối ở bước 3: Approve hoặc Cancel A (ghi lựa chọn), kiểm tồn tương ứng 0 hoặc T.

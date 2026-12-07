# TC-SOUT-005 — Tạo phiếu Withdraw: Pending, chưa trừ tồn (OUT-01)
- **Story/AC**: US-07 AC-07-07, AC-07-08; US-08 AC-08-02; US-10 AC-10-04
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-06 (chạy TC-SOUT-012, 013 ngay trước; TC-SLOT-001 bước 1 ngay trước)

## Điều kiện tiên quyết
CP1: ITM-C = 342 (C1 246, C2 96).
## Dữ liệu test
DS OUT-01: M2, Withdraw, Operator demo01, Date 2026-12-06, Desc `QA-AUTO-Châm máy VM-A`, ITM-C 60 từ C2 (chọn tay).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add Item, chọn ITM-C, mở Batch Selection | 2 batch: C1 avail **246** (2027-06-30), C2 avail **96** (2026-12-13); tổng avail **342** |
| 2 | Required Quantity 60, phân bổ tay C2 = 60, C1 = 0; Add; Submit | Tạo thành công |
| 3 | Danh sách Stock Out | Phiếu `SO-yyyyMMdd-nnnn` [A-13], Status **Pending**, operator demo01, ITM-C 60, có Approve/Cancel |
| 4 | Item Management ITM-C | Stock **342**; C1 246, C2 96 [A-16, chờ Q-16] |
| 5 | Stock History ITM-C | Vẫn 2 dòng [A-16, chờ Q-10c] |

## Ghi chú
Ghi số phiếu vào DS mục 6.

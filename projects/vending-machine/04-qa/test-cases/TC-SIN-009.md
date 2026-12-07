# TC-SIN-009 — Total Quantity = 0 không được thêm
- **Story/AC**: US-03 AC-03-05
- **Loại**: Boundary / Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Stock In Add, M2, Purchase In, Desc `QA-AUTO-total 0`. Ghi tồn ITM-X = T.
## Dữ liệu test
ITM-X: (Carton 0, UPC 24, Loose 0); (tất cả trống).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Carton 0, UPC 24, Loose 0, Add | Total 0; báo lỗi/nút Add disabled |
| 2 | Để trống cả 3 ô, Add | Như trên |
| 3 | Nếu dòng 0 được thêm: Submit | Phải bị chặn. Nếu tạo được phiếu → bug; ghi số phiếu, tồn ITM-X vẫn = T |
| 4 | Biên dưới hợp lệ: Loose 1, Add (không Submit) | Total **1**, thêm được |

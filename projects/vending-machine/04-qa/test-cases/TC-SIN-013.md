# TC-SIN-013 — Nhập tay trùng Batch/Invoice No. trong cùng merchant
- **Story/AC**: US-02 AC-02-07
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy sau ST-01)

## Điều kiện tiên quyết
IN-01 đã tạo. Ghi tồn ITM-X = T.
## Dữ liệu test
Purchase In M2, Date hôm nay, Desc `QA-AUTO-trùng số phiếu`, ITM-X Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | No. = `QA-AUTO-INV-C001`, Submit | [A-13, chờ Q-13] Lỗi trùng số, không lưu; ITM-X = T |
| 2 | No. = `qa-auto-inv-c001`, Submit | Như trên (không phân biệt hoa thường) |
| 3 | Nếu bước nào tạo được phiếu | Ghi bug; kiểm ITM-C vẫn không đổi, và hai phiếu trùng số có làm lẫn batch/Stock History không |
| 4 | Lọc danh sách M2 theo `QA-AUTO-INV-C001` | Theo đề xuất: đúng 1 phiếu (IN-01) |

## Ghi chú
Trùng số **khác merchant** kiểm ở TC-SCOPE-002 (IN-M1).

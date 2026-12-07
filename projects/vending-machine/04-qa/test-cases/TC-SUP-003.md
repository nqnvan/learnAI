# TC-SUP-003 — Trùng Code/Name trong cùng merchant; trùng giữa hai merchant
- **Story/AC**: US-01 AC-01-05
- **Loại**: Negative / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-00d

## Điều kiện tiên quyết
TC-SUP-001 đã đạt (SUP-N tồn tại ở M2).
## Dữ liệu test
SUP-N, SUP-N1 (DS mục 1.3).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add: M2, Code `QA-AUTO-SUP-LC02`, Name ` qa-auto phân phối lion city ` (chữ thường, có khoảng trắng đầu/cuối) | Chờ Q-26 (đề xuất: báo trùng Name, không lưu) |
| 2 | Add: M2, Code `qa-auto-sup-lc01` (chữ thường), Name `QA-AUTO NCC trùng code` | Chờ Q-26 (đề xuất: báo trùng Code, không lưu). Nếu backend trả lỗi, thông báo phải nói rõ lý do, không phải lỗi 500/thông báo trống |
| 3 | Add: **M1** `merchant-demo-1`, Code `QA-AUTO-SUP-LC01`, Name `QA-AUTO Phân phối Lion City` | Lưu thành công (cùng Code + Name ở merchant khác được phép) — đây là SUP-N1 |
| 4 | Lọc Supplier Name `QA-AUTO Phân phối Lion City`, Merchant trống | Thấy ít nhất 2 dòng: một M2, một M1 |

## Ghi chú
Nếu bước 1/2 lưu được: ghi hành vi, đặt dòng thừa Active = off.

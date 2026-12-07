# TC-SUP-001 — Tạo supplier mới hợp lệ trên merchant-demo-2
- **Story/AC**: US-01 AC-01-03, AC-01-01
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có (CRUD ổn định)
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-00a

## Điều kiện tiên quyết
Đăng nhập admin. Chưa có supplier Code `QA-AUTO-SUP-LC01` ở merchant-demo-2.
## Dữ liệu test
SUP-N (DS mục 1.3): Merchant `merchant-demo-2`; Supplier Code `QA-AUTO-SUP-LC01`; Supplier Name `QA-AUTO Phân phối Lion City`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở `/CMS/inventory/suppliers` | Danh sách có cột Code, Name, Merchant, Merchant Group, Status, Edit; ghi lại tổng số dòng N (lúc khám phá: 5) |
| 2 | Bấm Add Supplier | Dialog có đúng 3 trường: Merchant, Supplier Code `*`, Supplier Name `*` (ghi lại nếu khác) |
| 3 | Chọn Merchant, nhập Code và Name, lưu | Dialog đóng, có thông báo thành công, không lỗi |
| 4 | Lọc Merchant = `merchant-demo-2` | Có dòng Code `QA-AUTO-SUP-LC01`, Name đúng nguyên văn (giữ dấu tiếng Việt), Merchant `merchant-demo-2`, Status Active; tổng toàn danh sách = N + 1 |
| 5 | Mở Stock In → Add, chọn Merchant `merchant-demo-2`, mở dropdown Supplier (không Submit) | Có None, `coca cola`, `pepsi`, `QA-AUTO Phân phối Lion City` |
| 6 | Đổi Merchant sang `merchant-demo-1`, mở Supplier | Không có SUP-N (chưa tạo SUP-N1) và không có `coca cola`/`pepsi` của M2 |

## Ghi chú
Thông tin liên hệ/địa chỉ không tồn tại trên UI (O-23) — không kiểm. DS = `04-qa/test-data/realistic-dataset.md`.

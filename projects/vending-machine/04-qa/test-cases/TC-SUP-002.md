# TC-SUP-002 — Bỏ trống / chỉ khoảng trắng Supplier Code và Supplier Name
- **Story/AC**: US-01 AC-01-04
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đăng nhập admin, ở `/CMS/inventory/suppliers`. Ghi số supplier hiện có của merchant-demo-2 = N.
## Dữ liệu test
Merchant `merchant-demo-2`. Code hợp lệ `QA-AUTO-SUP-NEG1`; Name hợp lệ `QA-AUTO NCC negative`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add Supplier: Code trống, Name hợp lệ, lưu | Không lưu (nút disabled hoặc báo lỗi bắt buộc tại Code) |
| 2 | Code hợp lệ, Name trống, lưu | Không lưu, lỗi tại Name |
| 3 | Code = 3 khoảng trắng, Name hợp lệ | Không lưu, lỗi tại Code |
| 4 | Code hợp lệ, Name = 3 khoảng trắng | Không lưu, lỗi tại Name |
| 5 | Đóng dialog, tải lại danh sách | Số supplier M2 vẫn = N; không có dòng Code/Name rỗng |

## Ghi chú
Nếu bước 3/4 lưu được → ghi bug, đổi Name dòng rác thành `QA-AUTO rác` và Active = off.

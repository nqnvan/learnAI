# TC-SUP-004 — Add Supplier khi bỏ trống Merchant (O-24)
- **Story/AC**: US-01 AC-01-03, AC-01-04 (O-24)
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đăng nhập admin, ở Suppliers; ghi tổng số supplier = N.
## Dữ liệu test
Merchant: để trống; Code `QA-AUTO-SUP-NOMER`; Name `QA-AUTO NCC không merchant`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Add Supplier, không chọn Merchant, nhập Code + Name, lưu | Chờ Q-26/Q-28 (đề xuất: báo "Merchant is required", không lưu). Bắt buộc ở mọi phương án: không lỗi 500, không treo dialog |
| 2 | Tải lại danh sách | Theo đề xuất: tổng = N. Nếu lưu được: ghi giá trị cột Merchant / Merchant Group của dòng mới |
| 3 | (chỉ khi lưu được) Mở Stock In Add, chọn lần lượt M2 rồi M1, mở Supplier | Supplier không merchant **không** được lọt vào dropdown của merchant (nếu lọt → ghi bug phạm vi dữ liệu) |
| 4 | (chỉ khi lưu được) Edit dòng đó, tắt Active | Lưu được; Status = Inactive |

## Ghi chú
O-24: Merchant ở dialog Add không có `*`.

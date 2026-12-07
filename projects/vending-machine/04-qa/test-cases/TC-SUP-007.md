# TC-SUP-007 — Danh sách Supplier: lọc, trạng thái rỗng, không có nút xóa
- **Story/AC**: US-01 AC-01-01, AC-01-02, AC-01-09
- **Loại**: UI / Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
TC-SUP-001, TC-SUP-003 đã chạy.
## Dữ liệu test
Supplier có sẵn: M1 `coca`, `aquafina`; M2 `coca cola`, `pepsi`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lọc Merchant = `merchant-demo-2` | Chỉ supplier M2 (gồm `coca cola`, `pepsi`, SUP-N); không có `coca`, `aquafina` |
| 2 | Lọc Supplier Name = `coca cola` | Chỉ trả supplier tên chứa `coca cola` (M2) |
| 3 | Lọc Status = Active rồi Inactive | Mỗi lần chỉ dòng đúng Status |
| 4 | Supplier Name = `QA-AUTO-khong-ton-tai-zzz` | Trạng thái rỗng, không lỗi |
| 5 | Xóa bộ lọc | Danh sách đầy đủ trở lại |
| 6 | Kiểm cột Action và dialog Edit | Không có nút Delete (AC-01-09: không xóa được qua UI; chỉ Inactive) |

## Ghi chú
Lọc Merchant Group: kiểm chọn group của M2 → chỉ supplier các merchant trong group đó.

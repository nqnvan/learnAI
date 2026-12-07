# TC-TYP-007 — Sửa/xóa type: type hệ thống bất biến, ghi nhận có màn quản lý type không
- **Story/AC**: US-04 AC-04-09, AC-04-11
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Không (khảo sát)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Admin; TC-TYP-002 đạt.
## Dữ liệu test
M2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở dropdown Type (Stock In/Out), rà menu Inventory tìm màn quản lý type | Ghi nhận có/không nút sửa, xóa |
| 2 | Type hệ thống `Purchase In`, `Operator Return`, `Withdraw`, `Write Off` | Không có thao tác sửa/xóa |
| 3 | Nếu có sửa/xóa type tùy biến đã dùng (TY-IN) | Chờ Q-20 (đề xuất: xóa bị chặn). **Không xóa**, chỉ ghi nhận hộp xác nhận |

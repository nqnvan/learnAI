# TC-TYP-002 — Tạo type IN tùy biến ngay trong form Stock In
- **Story/AC**: US-04 AC-04-02, AC-04-03
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-00c

## Điều kiện tiên quyết
Đăng nhập admin; M2 chưa có type IN `QA-AUTO Điều chuyển nội bộ`.
## Dữ liệu test
TY-IN (DS 1.4).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In Add, M2, Type → `+ Create new type…`, nhập `QA-AUTO Điều chuyển nội bộ`, lưu | Tạo thành công và **được chọn sẵn** ở trường Type |
| 2 | Tải lại trang, chọn M2, mở Type | Type mới có trong danh sách, đúng 1 lần |
| 3 | Chọn M1, mở Type | Không có type này [chờ Q-20: theo merchant] |
| 4 | Stock Out Add, M2, mở Type (trước TC-TYP-003) | Không có type này (type IN không lẫn sang OUT) |
| 5 | Mở danh sách Stock In, bộ lọc Type | Ghi nhận type mới có trong bộ lọc |

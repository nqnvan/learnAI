# TC-STK-010 — Cột Merchant Group và Warehouse Stock của merchant chưa bật kho (O-10, O-22)
- **Story/AC**: US-10 AC-10-10, AC-10-07; US-14 AC-14-08
- **Loại**: UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Không (đối chiếu dữ liệu)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc

## Điều kiện tiên quyết
Admin.
## Dữ liệu test
M1, M2; một merchant đang tắt Inventory Support có item.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Merchant List: ghi group của M1, M2 và 3 merchant khác thấy "Group A1 - edit" | — |
| 2 | Item Management: so cột Merchant Group | Khớp cấu hình; merchant không group hiện `-` |
| 3 | Lọc item của merchant tắt kho | [A-17, chờ Q-17] Warehouse Stock `-`/ẩn, không nút Stock History (O-22: hiện vẫn hiển thị) |

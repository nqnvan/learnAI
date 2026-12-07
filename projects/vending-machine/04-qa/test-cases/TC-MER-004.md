# TC-MER-004 — Submit form mở sẵn sau khi merchant bị tắt kho
- **Story/AC**: US-12 AC-12-10
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: **Blocked (Q-06)**

## Điều kiện tiên quyết
Merchant test được phép tắt.
## Dữ liệu test
Purchase In, 1 item, Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tab 1 mở form Stock In đã điền; tab 2 tắt Inventory Support | — |
| 2 | Tab 1 Submit | Server từ chối, báo merchant không hỗ trợ kho; không tạo phiếu |

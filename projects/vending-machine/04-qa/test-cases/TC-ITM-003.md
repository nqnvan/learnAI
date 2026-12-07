# TC-ITM-003 — Sửa giá item đang có tồn không làm đổi dữ liệu kho
- **Story/AC**: US-15 AC-15-02
- **Loại**: Positive (hồi quy)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy sau CP3 — ST-28)

## Điều kiện tiên quyết
Chuỗi dataset đã tới CP3; ITM-S Warehouse Stock = 25, Stock History 6 dòng.
## Dữ liệu test
ITM-S: giá bán 2.00 → **2.20**.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chụp Warehouse Stock, batch, Stock History ITM-S | Stock 25; Sn-a Rem 0 (hoặc ẩn), Sn-b 25; 6 dòng |
| 2 | Edit ITM-S, đổi giá 2.20, Save | Lưu thành công; danh sách hiện 2.20 |
| 3 | Xem lại Warehouse Stock, batch, Stock History | Giống hệt bước 1: 25 / Sn-b 25 / 6 dòng cùng Quantity |
| 4 | Mở phiếu IN-02 (`QA-AUTO-INV-L001`) | Unit Price dòng ITM-S vẫn **1.10** (giá nhập không bị đổi theo giá bán) |
| 5 | Đổi lại giá 2.00 | Lưu thành công |

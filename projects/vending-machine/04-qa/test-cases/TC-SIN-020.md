# TC-SIN-020 — Sửa/xóa dòng trước Submit; đổi Merchant sau khi đã thêm item
- **Story/AC**: US-03 AC-03-12; US-02 AC-02-14
- **Loại**: Positive / UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Form Stock In mới. **Không Submit.**
## Dữ liệu test
M2, Purchase In, Supplier `coca cola`; ITM-X Carton 1, UPC 10, Loose 0.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm dòng | Total 10 |
| 2 | Sửa dòng (nếu UI có): Loose 5 | Total 15 |
| 3 | Xóa dòng | Bảng rỗng |
| 4 | Thêm lại, đổi Merchant sang M1 | [A-28] Hộp xác nhận; xác nhận → Type, Supplier, bảng item bị xóa. Tuyệt đối không giữ ITM-X (M2) dưới M1 |
| 5 | Rời trang | Không phiếu mới |

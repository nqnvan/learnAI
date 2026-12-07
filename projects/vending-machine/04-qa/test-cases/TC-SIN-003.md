# TC-SIN-003 — Purchase In nhập theo thùng + lẻ với số invoice nhập tay (IN-01)
- **Story/AC**: US-02 AC-02-11; US-03 AC-03-02, AC-03-10, AC-03-13; US-10 AC-10-03
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-01

## Điều kiện tiên quyết
ITM-C tồn 0 (TC-ITM-001).
## Dữ liệu test
DS mục 2, IN-01: M2, Purchase In, 2026-11-30 08:30, Supplier `coca cola`, No. `QA-AUTO-INV-C001`, Desc `QA-AUTO-Nhập Coca lô 1 theo thùng`; ITM-C: Unit Price 0.85, Carton 10, Unit Per Carton 24, Loose 6, Exp 2027-06-30.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In Add, điền header đúng dữ liệu | Form nhận giá trị quá khứ |
| 2 | Add Item, tìm `QA-AUTO Coca`, nhập Unit Price, Carton, UPC, Loose, Expiry | Total Quantity tự hiện **246**; ô Total không sửa tay được [công thức A-27] |
| 3 | Add, rồi Submit | Thành công; phiếu `QA-AUTO-INV-C001`, Status **Completed** [A-15] |
| 4 | Stock In list, lọc Batch No. `QA-AUTO-INV-C001`, Merchant M2 | 1 dòng: Receipt Date 30/11/2026 08:30, Supplier `coca cola`, Type Purchase In, ITM-C **246**, Exp 2027-06-30, Performed By = user đang đăng nhập |
| 5 | Item Management, ITM-C | Warehouse Stock **246**; 1 batch `QA-AUTO-INV-C001` Rem **246**, Exp 2027-06-30 |
| 6 | Stock History ITM-C | 1 dòng: Purchase In, **+246**, Receipt # `QA-AUTO-INV-C001`, Supplier `coca cola`, Collected By trống; ghi Date hiển thị |

## Ghi chú
Điền DS mục 6.

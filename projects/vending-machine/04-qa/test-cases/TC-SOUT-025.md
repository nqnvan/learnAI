# TC-SOUT-025 — Item chưa có tồn: avail 0, không thêm được; sau đó nhập tồn sandbox
- **Story/AC**: US-08 AC-08-14
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-00b (ngay sau TC-ITM-001)

## Điều kiện tiên quyết
ITM-X tồn 0, chưa có phiếu nào.
## Dữ liệu test
IN-X (DS mục 2).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock Out Add, M2, Withdraw, Add Item, tìm ITM-X | avail **0** (hoặc item không chọn được); không có batch |
| 2 | Required 1, Add | Không thêm được |
| 3 | Rời form; tạo IN-X (Purchase In, ITM-X Loose 10, Exp 2027-12-31) | Completed; Warehouse Stock ITM-X = **10** |

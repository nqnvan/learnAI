# TC-SIN-005 — Batch/Invoice No. để trống: hệ thống tự sinh số SI (IN-03)
- **Story/AC**: US-02 AC-02-06, AC-02-11
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-03

## Điều kiện tiên quyết
ITM-A tồn 0. Trước khi tạo: lọc Stock In M2 xem số `SI-20261206-*` và `SI-20261201-*` lớn nhất đang có (ghi lại).
## Dữ liệu test
DS IN-03: 2026-12-01 09:00, Supplier `pepsi`, No. **trống**, Desc `QA-AUTO-Nhập Aquafina 5 thùng`; ITM-A 0.55, Carton 5, UPC 12, Loose 0, Exp 2027-05-31.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Thêm item | Total **60** |
| 2 | Submit | Completed |
| 3 | Đọc số phiếu ở danh sách | Đúng mẫu `^SI-\d{8}-\d{4}$`; `nnnn` = số lớn nhất cùng ngày của M2 + 1 (hoặc 0001) [A-13] |
| 4 | So `yyyyMMdd` với ngày tạo (20261206) và Receipt Date (20261201) | [A-13, chờ Q-13] đề xuất: ngày tạo. Ghi giá trị thật |
| 5 | Item Management ITM-A | Stock **60**, batch = số phiếu vừa sinh, Rem 60, Exp 2027-05-31 |
| 6 | Stock History ITM-A | Purchase In **+60**, Supplier `pepsi` |

# TC-ITM-004 — Xóa item còn Warehouse Stock > 0 phải bị chặn
- **Story/AC**: US-15 AC-15-04, AC-15-07
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy cuối phiên, sau mọi TC dùng ITM-X)

## Điều kiện tiên quyết
ITM-X (sandbox) có Warehouse Stock > 0. Ghi số tồn = T và số dòng Stock History = H.
## Dữ liệu test
ITM-X. **Không** thực hiện trên ITM-C/A/S.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 0 | Edit ITM-X, xem trường Merchant, **không Save**, đóng | [A-18, chờ Q-18] Merchant bị khóa. Nếu đổi được: ghi nhận (không lưu) |
| 1 | Item Management, bấm Delete ITM-X, xác nhận | [A-18, chờ Q-18] Bị chặn, thông báo nêu lý do còn tồn kho |
| 2 | Tải lại danh sách | ITM-X còn; Warehouse Stock = T; Stock History = H dòng |
| 3 | (nếu bước 1 xóa được) Mở Stock In list lọc `QA-AUTO-INV-X001`; mở Stock Out Add tìm ITM-X | Ghi nhận: phiếu cũ còn tên item không; item còn chọn được không; tồn T biến đi đâu. Ghi bug mức High (mất dấu tồn kho) |

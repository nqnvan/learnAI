# TC-ITM-006 — Inventory Image: tải ảnh hợp lệ và file sai định dạng
- **Story/AC**: US-15 AC-15-08
- **Loại**: Positive / Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Không (file chooser)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-A tồn tại.
## Dữ liệu test
Ảnh PNG bất kỳ ≤ 200 KB trên máy thực thi; `04-qa/test-data/files/invalid-image.txt`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Edit ITM-A, ô Inventory Image: ghi lại định dạng/kích thước UI cho phép; tải PNG; Save | Lưu thành công; ảnh hiển thị khi mở lại |
| 2 | Tải `invalid-image.txt` (chọn "All files" nếu hộp thoại lọc) | Báo lỗi định dạng; ảnh cũ giữ nguyên sau Save/tải lại |
| 3 | Kiểm Warehouse Stock ITM-A | Không đổi so với trước bước 1 |

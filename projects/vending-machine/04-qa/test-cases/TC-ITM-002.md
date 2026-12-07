# TC-ITM-002 — Edit item không có mô tả không được hiển thị "undefined" (O-11)
- **Story/AC**: US-15 AC-15-03
- **Loại**: Negative / UI
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đăng nhập admin.
## Dữ liệu test
Item mới M2: Name `QA-AUTO Item không mô tả`, SKU `899QA00000066`, giá 1.00, Description **để trống** (ngoại lệ có chủ đích với quy ước Description).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo item trên, Description trống | Lưu thành công |
| 2 | Bấm Edit item vừa tạo | Ô Description **rỗng**; không chứa chữ `undefined` hay `null` |
| 3 | Không sửa gì, bấm Save | Lưu thành công |
| 4 | Mở Edit lại | Description vẫn rỗng; không thành `undefined` |
| 5 | Sửa Description = `QA-AUTO-đã bổ sung mô tả`, Save, mở lại | Giữ đúng chuỗi đã nhập |

## Ghi chú
Nếu bước 2 hiện `undefined` → bug tái hiện O-11; bước 4 cho biết chuỗi có bị lưu vào DB không. Chỉ thao tác trên item QA-AUTO.

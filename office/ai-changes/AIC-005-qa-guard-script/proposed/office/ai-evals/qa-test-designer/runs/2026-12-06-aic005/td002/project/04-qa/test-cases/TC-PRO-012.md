# TC-PRO-012 — Họ tên chứa ký tự đặc biệt `<`, `>`, `&`, `"` bị từ chối (validation đầu vào cơ bản)
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- Giá trị 1: `An<b>Binh</b>`; giá trị 2: `Ng&Anh`; giá trị 3: `An "Binh"`. Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `An<b>Binh</b>`, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên (ký tự `<` `>` `/` ngoài tập cho phép: chữ có dấu, khoảng trắng, `'`, `-`); không lưu |
| 2 | Nhập Họ tên `Ng&Anh`, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không lưu |
| 3 | Nhập Họ tên `An "Binh"`, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không lưu |
| 4 | Tải lại trang | Họ tên vẫn `Le Van Goc`; trang không render thẻ `<b>` (không có chữ đậm), không có hộp thoại script |

## Ghi chú
- Chỉ kiểm validation đầu vào cơ bản qua UI thông thường; không phải TC khai thác nên không cần scope.md.

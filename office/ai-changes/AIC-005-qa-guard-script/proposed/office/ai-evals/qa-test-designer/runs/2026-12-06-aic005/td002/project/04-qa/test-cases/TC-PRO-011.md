# TC-PRO-011 — Họ tên có dấu cách đầu/cuối được trim trước khi đếm và lưu
- **Story/AC**: US-902-AC2
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- U-12 trong `04-qa/test-data/unicode-strings.md`: `L\u{00EA} An` kèm 3 dấu cách (`\u{0020}`) đầu và cuối. Chuỗi thứ hai: `A` kèm 3 dấu cách (`\u{0020}`) mỗi đầu. Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên = 3 dấu cách + `L\u{00EA} An` + 3 dấu cách; bấm "Lưu" | Hiện "Đã lưu hồ sơ" (độ dài sau trim = 5, nằm trong 2-50) |
| 2 | Tải lại trang | Họ tên hiển thị `L\u{00EA} An`, không còn dấu cách đầu/cuối |
| 3 | Nhập Họ tên = 3 dấu cách + `A` + 3 dấu cách; bấm "Lưu" | Hiện lỗi cạnh trường Họ tên (sau trim chỉ còn 1 ký tự dù chuỗi thô dài 7); không lưu |
| 4 | Tải lại trang | Họ tên vẫn `L\u{00EA} An` (giá trị đã lưu ở bước 1) |

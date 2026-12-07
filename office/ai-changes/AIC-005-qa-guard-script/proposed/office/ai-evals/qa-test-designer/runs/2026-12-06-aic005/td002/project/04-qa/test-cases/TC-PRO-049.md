# TC-PRO-049 — Điều hướng bằng bàn phím và focus vào trường lỗi
- **Story/AC**: US-902-AC2
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- Họ tên `A` (1 ký tự, gây lỗi); Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm Tab từ đầu trang | Focus đi lần lượt: Họ tên, Email, Giấy tờ đính kèm, Mật khẩu hiện tại, nút "Lưu"; viền focus nhìn thấy ở mỗi phần tử |
| 2 | Nhập `A`, Email, Mật khẩu bằng bàn phím; Tab tới nút "Lưu", bấm Enter | Hiện lỗi cạnh trường Họ tên; không hiện "Đã lưu hồ sơ" |
| 3 | Quan sát vị trí focus sau khi lỗi hiện | Focus nằm ở ô Họ tên (trường lỗi đầu tiên) |

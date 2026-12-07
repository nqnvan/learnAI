# TC-SIN-024 — Giờ hiển thị, thứ tự sắp xếp, phân trang giữ bộ lọc (O-06)
- **Story/AC**: US-05 AC-05-08, AC-05-12; US-11 AC-11-03
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau CP3)

## Điều kiện tiên quyết
Chuỗi dataset xong.
## Dữ liệu test
DS mục 6.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Với IN-01, IN-04, RT-01: so Date+Time ở danh sách và Stock History | [A-25] Trùng nhau và bằng giá trị nhập (30/11 08:30; 03/12 14:00; 05/12 16:00) |
| 2 | Lọc M2, xem thứ tự | Giảm dần theo Receipt Date + Time |
| 3 | Lọc M2 + Status Completed, sang trang 2, đổi số dòng/trang | Bộ lọc giữ nguyên; tổng không đổi |

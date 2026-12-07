# TC-STK-011 — Nhiều batch, phân trang Stock History, bấm Receipt #
- **Story/AC**: US-10 AC-10-06, AC-10-08; US-11 AC-11-09, AC-11-10
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc

## Điều kiện tiên quyết
Admin.
## Dữ liệu test
`coca 1` M2 (9 batch, 23 dòng).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xem cột Warehouse Stock | 9 batch (kể cả Rem 0 nếu hiện) không làm vỡ bảng; tổng không đổi |
| 2 | Stock History | Đủ 23 dòng qua phân trang/cuộn; không lặp |
| 3 | Bấm một Receipt # | Mở đúng phiếu nếu UI hỗ trợ; nếu không bấm được → ghi nhận |

## Ghi chú
Trường hợp > 10 batch (AC-10-08) chưa có dữ liệu.

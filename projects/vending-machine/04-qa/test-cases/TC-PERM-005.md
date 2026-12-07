# TC-PERM-005 — Người tạo tự Approve phiếu của mình (ghi nhận)
- **Story/AC**: US-13 AC-13-08; US-09 AC-09-13
- **Loại**: Security (tách bạch nhiệm vụ)
- **Ưu tiên**: P2
- **Ứng viên automation**: Không (chờ Q-23)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — quan sát trong ST-07 và ST-14; Chờ Q-23

## Điều kiện tiên quyết
Cùng tài khoản admin tạo và duyệt.
## Dữ liệu test
OUT-01, RT-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Khi chạy ST-07, ST-14: có nút Approve cho phiếu do chính mình tạo? | Chờ Q-23 (ghi nhận) |
| 2 | Sau Approve: chi tiết phiếu / Stock History có lưu người duyệt và thời điểm | [A-15] Có; nếu không → ghi khoảng trống kiểm toán |

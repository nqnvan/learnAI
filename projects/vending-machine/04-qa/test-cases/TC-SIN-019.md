# TC-SIN-019 — Unit Price: trống, âm, 3 chữ số thập phân
- **Story/AC**: US-03 AC-03-07
- **Loại**: Boundary / Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Add Item ITM-X (giá bán 0.80). Không Submit trừ bước 4.
## Dữ liệu test
Unit Price: trống, `-0.01`, `0`, `0.555`; Loose 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Trống, Add | [A-27] Dùng giá item 0.80 hoặc 0; ghi nhận |
| 2 | `-0.01` | Lỗi; không thêm |
| 3 | `0.555` | Chờ Q-27 (đề xuất: lỗi > 2 chữ số thập phân; không làm tròn âm thầm) |
| 4 | `0`, Add, Submit (Desc `QA-AUTO-giá 0`) | Tạo được; chi tiết hiện 0.00; ITM-X +1 |

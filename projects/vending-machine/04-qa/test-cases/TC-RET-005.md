# TC-RET-005 — Write Off lớn hơn số trả về hoặc âm
- **Story/AC**: US-06 AC-06-07
- **Loại**: Boundary / Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Không (chờ Q-10)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chỉ khi form RET có trường Write Off — nếu không, ghi N/A)

## Điều kiện tiên quyết
ITM-X; tồn = T.
## Dữ liệu test
RET M2, Desc `QA-AUTO-W lớn hơn R`: R = 4 với W = 5, W = 4, W = -1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | R 4, W -1 | Không được nhận (số âm) |
| 2 | R 4, W 5, Submit | Chờ Q-10 (đề xuất: lỗi W > R) |
| 3 | R 4, W 4 (biên), Submit | Chờ Q-10; ghi nhận có cho phép |
| 4 | Nếu tạo được phiếu: **Cancel** tất cả | ITM-X = T |

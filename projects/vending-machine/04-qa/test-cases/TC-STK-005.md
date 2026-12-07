# TC-STK-005 — Đối soát cuối ITM-C (có RET + Write Off): xác nhận/bác bỏ O-03 trên dữ liệu sạch
- **Story/AC**: US-11 AC-11-07, AC-11-08; US-06 AC-06-03; US-10 AC-10-09
- **Loại**: Positive (đối soát)
- **Ưu tiên**: P1
- **Ứng viên automation**: Không (chờ Q-10)
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — thu số liệu, kỳ vọng Chờ Q-10 · Chuỗi: CP3 (sau ST-28)

## Điều kiện tiên quyết
TC-STK-004 đã chạy.
## Dữ liệu test
DS mục 5.4 và bảng "Phân tích lệch".
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chép toàn bộ Stock History ITM-C | Chờ Q-10 (đề xuất: +246, +96, −60, +20, −5, −6) |
| 2 | Σ ledger có dấu | Chờ Q-10 (đề xuất **291**) |
| 3 | Warehouse Stock | Chờ Q-10 (đề xuất **291**; W=0: 296) |
| 4 | Σ Rem batch | Pass/fail ngay: = Warehouse Stock (đề xuất 240 + 36 + 15; hoặc 240 + 51 nếu RT-01 gộp vào C2 — Chờ Q-10b) |
| 5 | Δ = Warehouse Stock − Σ ledger; đối chiếu bảng phân tích DS 5.4 | Chờ Q-10 (đề xuất 0). Ghi kết luận: O-03 tái hiện / không tái hiện / dạng lệch |
| 6 | Tính thêm 2 biến thể: Σ bỏ dòng Write Off đi kèm RET; Σ coi RET là +(R) | Ghi cả 3 con số để PM gửi STYL |

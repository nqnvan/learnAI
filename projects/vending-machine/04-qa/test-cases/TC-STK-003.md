# TC-STK-003 — Checkpoint 2: đối soát ITM-C ngay sau Approve RET (trước mọi Write Off riêng)
- **Story/AC**: US-11 AC-11-07; US-10 AC-10-09; US-06 AC-06-03
- **Loại**: Positive (đối soát)
- **Ưu tiên**: P1
- **Ứng viên automation**: Không (chờ Q-10)
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — thu số liệu, Chờ Q-10 · Chuỗi: CP2 (sau ST-14)

## Điều kiện tiên quyết
ST-01..ST-14 xong.
## Dữ liệu test
DS mục 5.3.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chép bảng batch ITM-C | Chờ Q-10 (đề xuất: C1 246, C2 36, R1 15; nếu RT-01 gộp vào C2 cùng hạn 2026-12-13: C1 246, C2 51). C1 = 246 là pass/fail ngay |
| 2 | Warehouse Stock ITM-C | Pass/fail ngay: = Σ Rem batch. Giá trị: chờ Q-10 (đề xuất **297**; W=0: 302) |
| 3 | Chép Stock History ITM-C, cộng có dấu | Chờ Q-10 (đề xuất Σ = 246+96−60+20−5 = **297**) |
| 4 | Δ = Warehouse Stock − Σ ledger | Chờ Q-10 (đề xuất **0**). Ghi Δ và đối chiếu bảng phân tích DS 5.4 |
| 5 | Kiểm có dòng của OUT-02 (−40) hoặc RT-02 (+10) | Chờ Q-10c (đề xuất: không) |
| 6 | ITM-A, ITM-S | Không đổi so với CP1: 84, 162 (pass/fail ngay) |

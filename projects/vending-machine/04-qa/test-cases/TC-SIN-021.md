# TC-SIN-021 — Danh sách hiển thị Remaining; chi tiết hiển thị Received và Remaining (O-04)
- **Story/AC**: US-05 AC-05-06, AC-05-07, AC-05-09; US-10 AC-10-06
- **Loại**: Positive / UI
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy sau CP3 — ST-28)

## Điều kiện tiên quyết
Chuỗi dataset đã tới CP3.
## Dữ liệu test
IN-01, IN-02, IN-03, IN-04.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Danh sách M2, phiếu IN-02 `QA-AUTO-INV-L001` | ITM-S hiện Remaining: **0** (Exp 12-04) và **25** (Exp 01-31); Status Completed |
| 2 | Phiếu IN-03 (số tự sinh) | ITM-A **0 pcs**, Status vẫn **Completed** |
| 3 | Phiếu IN-01 / IN-04 | ITM-C **240** / **36**. IN-01 (C1) không phụ thuộc Q-10. IN-04 (C2): 36 nếu RT-01 tạo batch riêng; **51** (W=0: 56) nếu RT-01 được gộp vào C2 vì cùng hạn 2026-12-13 — Chờ Q-10b, ghi số thật |
| 4 | Mở chi tiết IN-02 (nếu có) | [A-25, chờ Q-25] Received **102**/**60**, Remaining **0**/**25**; có người tạo, thời điểm tạo. Nếu chi tiết chỉ có Remaining → ghi nhận không còn nơi xem số nhập ban đầu |

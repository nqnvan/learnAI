# Nhật ký dữ liệu test trên UAT (QA-AUTO)
Ngày thực thi: 2026-12-06 — Người thực hiện: Điều phối viên (trình duyệt) — Phạm vi ủy quyền: Q-06 (merchant-demo-1/2). CMS v1.12.0.153.

| Thời điểm | Tài khoản (vai trò) | Merchant | Loại | Định danh / số phiếu | Item | Số lượng | Trạng thái cuối | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| 2026-12-06 | actest01 (admin) | merchant-demo-2 | Supplier | QA-AUTO-SUP-LC01 / QA-AUTO Phân phối Lion City | — | — | Active | TC-SUP-001 PASS (toast "Supplier added.", 5→6 dòng) |
| 2026-12-06 | actest01 | merchant-demo-2 | Item | 899QA00000011 QA-AUTO Coca-Cola 320ml lon (ITM-C) | ITM-C | tồn 0 | Active | toast "Add success" |
| 2026-12-06 | actest01 | merchant-demo-2 | Item | 899QA00000028 QA-AUTO Aquafina 500ml (ITM-A) | ITM-A | tồn 0 | Active | |
| 2026-12-06 | actest01 | merchant-demo-2 | Item | 899QA00000035 QA-AUTO Snack khoai tây 52g (ITM-S) | ITM-S | tồn 0 | Active | |
| 2026-12-06 | actest01 | merchant-demo-2 | Item | 899QA00000042 QA-AUTO Kẹo dẻo 30g sandbox (ITM-X) | ITM-X | tồn 0 | Active | |
| 2026-12-06 | actest01 | merchant-demo-1 | Item | 899QA00000110 QA-AUTO Coca-Cola 320ml lon (ITM-C1) | ITM-C1 | tồn 0 | Active | cùng tên ITM-C nhưng khác merchant: cho phép |
| 2026-12-06 12:16 | actest01 | merchant-demo-2 | Stock In IN-01 | QA-AUTO-INV-C001 (Receipt Date 2026-11-30 08:30) | ITM-C | 246 (10×24+6), Exp 2027-06-30 | Completed | ST-01 PASS: Stock 246; batch Rem 246; ledger +246 |
| 2026-12-06 12:17 | actest01 | merchant-demo-2 | Stock In IN-02a | QA-AUTO-INV-L001 (Receipt 2026-11-30 10:00), Supplier QA-AUTO Phân phối Lion City | ITM-S | 102 (3×30+12), Exp 2026-12-04 | Completed | Tách từ IN-02 vì 1 item không thêm 2 lần vào 1 phiếu |
| 2026-12-06 12:18 | actest01 | merchant-demo-2 | Stock In IN-02b | QA-AUTO-INV-L002 (Receipt 2026-11-30 10:05) | ITM-S | 60 (2×30), Exp 2027-01-31 | Completed | |
| 2026-12-06 12:18 | actest01 | merchant-demo-2 | Stock In IN-03 | SI-20261206-0001 (tự sinh; Receipt 2026-12-01 09:00), Supplier pepsi | ITM-A | 60 (5×12), Exp 2027-05-31 | Completed | số tự sinh theo ngày tạo, không theo Receipt Date |
| 2026-12-06 12:19 | actest01 | merchant-demo-2 | Stock In IN-04 | QA-AUTO-INV-C002 (Receipt 2026-12-03 14:00), Supplier coca cola | ITM-C | 96 (4×24), Exp 2026-12-13 | Completed | |
| 2026-12-06 12:19 | actest01 | merchant-demo-2 | Type (IN) | QA-AUTO Điều chuyển nội bộ | — | — | Active | tạo bằng "+ Create new type…", tự được chọn vào phiếu |
| 2026-12-06 12:19 | actest01 | merchant-demo-2 | Stock In IN-05 | SI-20261206-0002 (Receipt 2026-12-04 09:30), type tùy biến, không supplier | ITM-A | 24 lẻ, Exp 2027-05-31 | Completed | |
| 2026-12-06 12:21 | actest01 | merchant-demo-2 | Stock In IN-X | QA-AUTO-INV-X001 (Receipt 2026-12-05 08:00) | ITM-X | 10 lẻ, Exp 2027-12-31 | Completed | sandbox cho TC negative |
| 2026-12-06 12:22 | actest01 | merchant-demo-1 | Stock In IN-M1 | QA-AUTO-INV-C001 (TRÙNG số với IN-01 ở M2) | ITM-C1 | 48 (2×24), Exp 2027-03-31 | Completed | O-07: hệ thống chấp nhận trùng số phiếu giữa 2 merchant; không có supplier (bỏ SUP-N1) |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-01 | SO-20261206-0001, Withdraw, Operator demo01, `QA-AUTO-Châm máy VM-A` | ITM-C | 60 từ C2 (2 thùng + 12 lẻ) | Completed (Approved) | ST-06: Pending không đổi tồn; ST-07: Approve → 282 [C1 246, C2 36] |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-02 | SO-20261206-0002, Withdraw, `QA-AUTO-Phiếu xuất tạo nhầm số lượng` | ITM-C | 40 từ C1 | Cancelled | ST-08: Pending không giữ chỗ (avail vẫn 282/246); ST-10: Cancel → tồn không đổi |
| 2026-12-06 13:26 | actest01 | merchant-demo-2 | Return RT-01 | RET-20261206-0001, Operator demo01 | ITM-C | 20 lẻ | Completed (Return to Stock 20) | form RET không có Write Off; Write Off/trả một phần chọn ở trang Approve |
| 2026-12-06 13:26 | actest01 | merchant-demo-2 | Return RT-02 | RET-20261206-0002 | ITM-C | 10 lẻ | Cancelled | |
| 2026-12-06 13:28 | actest01 | merchant-demo-2 | Return RT-03 (thêm, thử trả một phần) | RET-20261206-0003, Operator demo01 | ITM-X | 10 lẻ → Return to Stock 6 + Write Off 4 (lý do `QA-AUTO-Lon móp 4 cái`) | Completed | ITM-X: 10 → 16 |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-03 | SO-20261206-0003, Write Off | ITM-C | 6 từ C1 | Completed | Coca 296 |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-04 | SO-20261206-0004, Withdraw `QA-AUTO-Châm máy VM-B` | ITM-S | 30 từ Sn-b | Completed | |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-05 | SO-20261206-0005, Write Off `QA-AUTO-Hủy snack hết hạn 2026-12-04` | ITM-S | 100 từ Sn-a (hết hạn) | Completed | |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-06 | SO-20261206-0006, Withdraw `QA-AUTO-Châm máy VM-C` | ITM-A | 60 từ A1 (hết lô) | Completed | |
| 2026-12-06 | actest01 | merchant-demo-2 | Type (OUT) | QA-AUTO Điều chuyển nội bộ | — | — | Active | trùng tên với type IN, khác chiều: cho phép |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-07 | SO-20261206-0007, type tùy biến | ITM-A | 6 từ A2 | Completed | |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-08 | SO-20261206-0008, Withdraw `QA-AUTO-Phiếu để thử bấm Approve 2 lần` | ITM-S | 5 từ Sn-b | Completed | bấm Approve 3 lần: chỉ 1 lần trừ |
| 2026-12-06 | actest01 | merchant-demo-2 | Stock Out OUT-09 | SO-20261206-0009, Write Off `QA-AUTO-Hủy nốt 2 gói hết hạn` | ITM-S | 2 từ Sn-a | Completed | |
| 2026-12-06 | grouptest | Pulse VM v16 (381) | Supplier | QA-AUTO-SUP-P01 / QA-AUTO Pulse Beverage Wholesale | — | — | Active | dữ liệu tiếng Anh theo yêu cầu |
| 2026-12-06 17:20 | grouptest | Pulse VM v16 | Stock In | QA-AUTO-P-INV001, type Purchase In (tự tạo) | W1 30min Dose | 107 (5×20+7), Exp 2027-06-30 | Completed | |
| 2026-12-06 | grouptest | Pulse VM v16 | Stock Out | SO-20261206-0001 Withdraw `QA-AUTO Refill machine 1352 - reservation test A` | W1 30min Dose | 100 | Completed | tồn còn 7 |
| 2026-12-06 | grouptest | Pulse VM v16 | Stock Out | SO-20261206-0002 Withdraw `QA-AUTO Refill machine 1121 - reservation test B` | W1 30min Dose | 50 | Cancelled | duyệt bị từ chối (BUG-001) |

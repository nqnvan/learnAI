# TC-SOUT-011 — Withdraw / type tùy biến không được lấy lô đã hết hạn (O-13)
- **Story/AC**: US-08 AC-08-05; US-07 AC-07-09
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (chạy ngay trước ST-17, ITM-S = 162) — **không Submit**

## Điều kiện tiên quyết
ITM-S: Sn-a 102 (hết hạn 2026-12-04), Sn-b 60.
## Dữ liệu test
M2, demo01; type Withdraw và TY-OUT.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Type Withdraw, Add Item ITM-S, Batch Selection | Chờ Q-11 (đề xuất A-11: Sn-a nhãn Expired, không chọn được; avail để xuất = **60**). O-13: hiện có thể cho chọn, avail 162 |
| 2 | Thử Required 61 | Chờ Q-11 (đề xuất: chặn). Ghi hệ thống có tự lấy Sn-a không |
| 3 | Thử phân bổ tay Sn-a = 1, bấm Add | Chờ Q-11 (đề xuất: không cho) |
| 4 | Lặp bước 1 với TY-OUT | Như Withdraw |
| 5 | Rời form không Submit | ITM-S vẫn 162, không phiếu mới |

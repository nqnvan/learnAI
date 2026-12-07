# TC-SOUT-012 — Thứ tự gợi ý batch theo FEFO, hòa hạn theo FIFO (O-13)
- **Story/AC**: US-08 AC-08-02, AC-08-03
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau CP1, trước ST-06) — **không Submit**

## Điều kiện tiên quyết
CP1.
## Dữ liệu test
ITM-C: C1 (2027-06-30, nhập 11-30), C2 (2026-12-13, nhập 12-03). ITM-A: A1, A2 cùng 2027-05-31 (nhập 12-01, 12-04). ITM-S: Sn-a (2026-12-04), Sn-b (2027-01-31).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock Out Add, M2, Withdraw, Batch Selection ITM-C | Liệt kê đủ C1 246, C2 96. Thứ tự: chờ Q-11 (đề xuất FEFO: **C2 trước C1**) |
| 2 | Batch Selection ITM-A | A1 60, A2 24. Thứ tự: chờ Q-11 (đề xuất: A1 trước A2) |
| 3 | Type Write Off, Batch Selection ITM-S | Chờ Q-11 (đề xuất: Sn-a trước Sn-b) |
| 4 | Ghi lại thứ tự thật của 3 item (ảnh chụp) | Không lưu phiếu |

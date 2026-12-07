# TC-STK-007 — Phiếu Pending / Cancelled: tồn không đổi; ledger có ghi hay không
- **Story/AC**: US-11 AC-11-06; US-10 AC-10-04; US-06 AC-06-02
- **Loại**: Negative (đối soát)
- **Ưu tiên**: P1
- **Ứng viên automation**: Không (chờ Q-10)
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chạy xen: sau ST-08, ST-10, ST-12, ST-13

## Điều kiện tiên quyết
Chuỗi tới ST-08.
## Dữ liệu test
OUT-02, RT-01, RT-02.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Sau ST-08 (OUT-02 Pending): Stock + History ITM-C | Stock **282** [A-16]; có dòng OUT-02? Chờ Q-10c (đề xuất: không, 3 dòng) |
| 2 | Sau ST-10 (Cancelled) | Stock **282**; chờ Q-10c |
| 3 | Sau ST-12 (RT-01, RT-02 Pending) | Stock **282**; chờ Q-10c |
| 4 | Sau ST-13 (RT-02 Cancelled) | Stock **282**; chờ Q-10c |
| 5 | Ở mỗi mốc ghi số dòng ledger và Σ | Dữ liệu cho TC-STK-005 |

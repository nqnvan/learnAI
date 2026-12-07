# TC-STK-002 — Checkpoint 1: tồn, batch, ledger sau 5 phiếu nhập
- **Story/AC**: US-10 AC-10-01, AC-10-03; US-03 AC-03-13; US-11 AC-11-02
- **Loại**: Positive (đối soát)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: CP1 (sau ST-05)

## Điều kiện tiên quyết
IN-01..IN-05 đã tạo.
## Dữ liệu test
DS mục 5.2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | ITM-C | Stock **342** = C1 **246** (2027-06-30) + C2 **96** (2026-12-13) |
| 2 | ITM-A | Stock **84** = A1 **60** + A2 **24** (cùng 2027-05-31) |
| 3 | ITM-S | Stock **162** = Sn-a **102** (2026-12-04) + Sn-b **60** (2027-01-31) |
| 4 | Stock History ITM-C / ITM-A / ITM-S | Mỗi item **2** dòng; Σ = 342 / 84 / 162 |
| 5 | Chụp ảnh cả 3 Stock History | Lưu làm bằng chứng |

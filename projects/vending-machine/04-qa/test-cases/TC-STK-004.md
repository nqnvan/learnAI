# TC-STK-004 — Đối soát cuối item KHÔNG có Operator Return (ITM-A, ITM-S)
- **Story/AC**: US-11 AC-11-07, AC-11-02; US-10 AC-10-09
- **Loại**: Positive (đối soát)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — qa-manager 2026-12-06 (smoke set, `reviews/2026-12-06-manager-review.md`)
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: CP3 (sau ST-28) — AC phụ thuộc Q-10 ở US-11; chạy theo đề xuất (ledger chỉ ghi phiếu Completed), "Chờ Q-10" cho phán quyết cuối

## Điều kiện tiên quyết
ST-01..ST-28 xong.
## Dữ liệu test
DS mục 5.4.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock History ITM-A | **4** dòng: +60, +24, −60, −6 |
| 2 | Σ ledger / Warehouse Stock / Σ Rem ITM-A | **18 / 18 / 18** (A1 0, A2 18) |
| 3 | Stock History ITM-S | **6** dòng: +102, +60, −30, −100, −5, −2 |
| 4 | Σ ledger / Warehouse Stock / Σ Rem ITM-S | **25 / 25 / 25** (Sn-a 0, Sn-b 25) |
| 5 | Không có dòng nào cho phiếu Pending/Cancelled | Đúng [chờ Q-10c] |
| 6 | Nếu Δ ≠ 0 | Bug High: kèm toàn bộ dòng ledger, batch, số phiếu (O-03 tái hiện ở luồng không có RET) |

## Ghi chú
Warehouse Stock ≠ Σ Rem là fail ngay, không phụ thuộc Q-10.

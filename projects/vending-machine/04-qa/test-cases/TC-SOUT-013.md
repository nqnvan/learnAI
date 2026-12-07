# TC-SOUT-013 — Tự phân bổ Required Quantity vượt một lô (FEFO)
- **Story/AC**: US-08 AC-08-04
- **Loại**: Positive / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready (sau CP1, trước ST-06) — **không Submit**

## Điều kiện tiên quyết
CP1: ITM-C C1 246, C2 96.
## Dữ liệu test
Required Quantity 96, 100.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Withdraw, ITM-C, Required 100, không chọn batch tay | Ghi nhận có tự phân bổ không. Chờ Q-11 (đề xuất: **C2 = 96, C1 = 4**) |
| 2 | Required 96 | Chờ Q-11 (đề xuất: C2 = 96, C1 = 0) |
| 3 | Σ phân bổ ở mọi trường hợp | = Required Quantity (tính pass/fail); không batch nào vượt avail |
| 4 | Phân bổ tay lệch tổng (Required 100, C2 = 90, C1 = 0), Add | Bị chặn: tổng phân bổ ≠ Required (hoặc Required tự cập nhật rõ ràng — ghi nhận) |
| 5 | Rời form | Không phiếu mới; ITM-C 342 |

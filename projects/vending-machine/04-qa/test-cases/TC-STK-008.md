# TC-STK-008 — Đối soát lại dữ liệu có sẵn `coca 1` / merchant-demo-2 (O-03)
- **Story/AC**: US-11 AC-11-08; US-06 AC-06-09; US-10 AC-10-02
- **Loại**: Positive (đối soát, chỉ đọc)
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — chỉ đọc, chạy bất kỳ lúc nào

## Điều kiện tiên quyết
Không thao tác gì trên `coca 1`.
## Dữ liệu test
`coca 1` M2. Số lúc khám phá: Stock 274 (batch 78,102,9,0,59,13,11,1,1); 23 dòng; nhập 371 − xuất 128 = 243.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Warehouse Stock và batch | Stock = Σ Rem (pass/fail ngay); đề xuất 274 nếu chưa ai thao tác — khác thì ghi số mới |
| 2 | Chép toàn bộ Stock History (mọi trang) vào báo cáo thực thi | Số dòng 23 (hoặc số mới) |
| 3 | Cộng theo từng Type và tổng có dấu | Chờ Q-10: Σ ledger = Warehouse Stock. Hiện nghi lệch **31** (243 vs 274) |
| 4 | Tra từng Receipt # của dòng Withdraw/Write Off/RET: trạng thái phiếu | Liệt kê dòng thuộc phiếu Pending/Cancelled; tính lại Σ sau khi loại chúng. Ghi Δ còn lại |
| 5 | Tính thêm biến thể loại Write Off của RET | Đối chiếu số lúc khám phá (256, còn lệch 18) |

## Ghi chú
Δ ≠ 0 sau khi chốt Q-10 → bug High.

# TC-SOUT-002 — Operator để trống hoặc "— None —" (O-15)
- **Story/AC**: US-07 AC-07-04
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
ITM-X có tồn T ≥ 1 (sau IN-X). Ghi số phiếu SO M2 = N.
## Dữ liệu test
M2, Withdraw, Desc `QA-AUTO-operator none`, ITM-X 1 (batch X1).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Điền đủ, không chọn Operator, Submit | Báo lỗi bắt buộc Operator; không tạo phiếu |
| 2 | Chọn `— None —`, Submit | Chờ Q-14 (đề xuất A-14: "Operator is required", không tạo) |
| 3 | Nếu tạo được phiếu: ghi số, xem cột Operator, sau đó **Cancel** | ITM-X = T; ghi bug nghi vấn O-15 |
| 4 | Đếm phiếu SO M2 | = N (theo đề xuất) |

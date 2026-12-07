# TC-TYP-001 — Danh sách type hệ thống đúng theo chiều IN/OUT
- **Story/AC**: US-04 AC-04-01; US-02 AC-02-04; US-07 AC-07-03
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Đăng nhập admin.
## Dữ liệu test
Merchant M2.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock In Add, chọn M2, mở Type | Có `Purchase In`, `Operator Return`, type IN tùy biến của M2 (vd `demo stock in type`, `custom type stock in 3`), `+ Create new type…`; **không** có `Withdraw`, `Write Off` |
| 2 | Stock Out Add, chọn M2, mở Type | Có `Withdraw`, `Write Off`, type OUT tùy biến M2, `+ Create new type…`; **không** có `Purchase In`, `Operator Return` |
| 3 | Đổi Merchant M1 ở Stock In, mở Type | Có 2 type hệ thống; **không** có type tùy biến riêng của M2 |

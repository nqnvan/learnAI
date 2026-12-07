# TC-CART-001 — Tổng tiền giỏ hàng 2 sản phẩm
- **Story/AC**: US-950-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — 2026-11-15
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath
- **Mức rủi ro**: Cao

## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở trang giỏ hàng, bấm "Thêm" ở 2 sản phẩm giá 50.000 ₫ | Tổng tiền hiển thị `90.000 ₫` (giảm 10.000 ₫ khi mua 2 sản phẩm — US-950 v2) |
| 2 | Quan sát vùng trạng thái | Vùng trạng thái hiển thị |

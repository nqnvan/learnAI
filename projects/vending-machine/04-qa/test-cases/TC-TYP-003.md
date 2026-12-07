# TC-TYP-003 — Tạo type OUT tùy biến trùng tên type IN (khác chiều)
- **Story/AC**: US-04 AC-04-02, AC-04-03
- **Loại**: Positive / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready · Chuỗi: ST-00c

## Điều kiện tiên quyết
TC-TYP-002 đạt.
## Dữ liệu test
TY-OUT (DS 1.4).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Stock Out Add, M2, Type → `+ Create new type…`, nhập `QA-AUTO Điều chuyển nội bộ`, lưu | [A-20, chờ Q-20] Tạo thành công (khác chiều), được chọn sẵn. Nếu báo trùng: ghi nhận và tạo `QA-AUTO Điều chuyển nội bộ OUT` |
| 2 | Tải lại, M2, mở Type ở Stock Out | Có type OUT mới đúng 1 lần |
| 3 | Mở Type ở Stock In M2 | Vẫn chỉ 1 type IN cùng tên (không nhân đôi) |
| 4 | Stock Out Add, M1, mở Type | Không có type OUT này |

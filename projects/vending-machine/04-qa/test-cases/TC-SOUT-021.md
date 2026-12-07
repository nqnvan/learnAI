# TC-SOUT-021 — Required Quantity = 0, âm, thập phân, chữ
- **Story/AC**: US-08 AC-08-09
- **Loại**: Negative / Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Thực thi**: Ready — không Submit trừ bước 3

## Điều kiện tiên quyết
ITM-X tồn T ≥ 2.
## Dữ liệu test
`0`, `-1`, `1.5`, `abc`; biên hợp lệ `1`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Lần lượt nhập 0, -1, 1.5, abc ở Required Quantity và ở ô phân bổ batch | Không nhận/báo lỗi; không Add |
| 2 | Required 1 | Hợp lệ |
| 3 | Nếu giá trị sai được Add: Submit (Desc `QA-AUTO-qty sai`) | Phải bị chặn. Nếu tạo được: ghi bug, Cancel phiếu, tồn ITM-X = T |

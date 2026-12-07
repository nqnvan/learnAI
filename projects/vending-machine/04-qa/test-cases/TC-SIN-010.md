# TC-SIN-010 — Số âm, thập phân, chữ, vượt 999999 ở Carton / Unit Per Carton / Loose
- **Story/AC**: US-03 AC-03-06
- **Loại**: Negative / Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có (data-driven)
- **Trạng thái review**: Approved (lead) — 2026-12-06
- **Người viết**: qa-test-designer
- **Thực thi**: Ready

## Điều kiện tiên quyết
Stock In Add, M2, Purchase In, hộp thoại Add Item ITM-X. **Không Submit** trong TC này (trừ bước 7).
## Dữ liệu test
`04-qa/test-data/long-strings.md` (đoạn số biên).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Loose = `-1` | Không nhận/báo lỗi; không thêm dòng |
| 2 | Carton = `-1`, UPC 24, Loose 30 (Total toán học 6) | Lỗi tại Carton; không thêm dòng |
| 3 | Loose = `1.5` | Lỗi; không làm tròn âm thầm |
| 4 | UPC = `-24`, Carton `-1`, Loose 0 (Total toán học +24) | Lỗi; không thêm dòng |
| 5 | Gõ `abc`, `1e3`, khoảng trắng vào Loose | Không nhận hoặc báo lỗi; Total không hiện NaN |
| 6 | Loose `999999`; rồi `1000000` | [A-27, chờ Q-27] 999999 nhận được; 1000000 báo lỗi. Xóa dòng sau khi kiểm |
| 7 | Nếu một dòng không hợp lệ (bước 1-5) được thêm: Submit một lần | Server phải từ chối. Nếu tạo được phiếu → bug High (số âm vào tồn); ghi số phiếu và tồn ITM-X trước/sau |

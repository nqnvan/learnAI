# TC-PROF-012 — Họ tên có khoảng trắng đầu/cuối được trim (2 ký tự sau trim)
- **Story/AC**: US-902-AC2
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: 3 dấu cách + `An` + 3 dấu cách (8 ký tự thô, 2 ký tự sau trim); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên có dấu cách đầu/cuối; nhập Email, Mật khẩu | Ô Họ tên chứa 8 ký tự |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" (độ dài tính sau trim = 2, hợp lệ) |
| 3 | Tải lại trang | Họ tên hiển thị `An`; giá trị lưu không còn dấu cách đầu/cuối (kiểm bằng response `GET /api/profile (giả định)`: `"An"`) |

## Ghi chú
Khôi phục Họ tên `Lê Minh Khoa` sau khi chạy.

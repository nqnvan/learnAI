# TC-PROF-014 — Họ tên 50 ký tự kèm dấu cách đầu/cuối (52 ký tự thô) được chấp nhận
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
- Họ tên: 1 dấu cách + NAME-50 (`04-qa/test-data/long-strings.md`) + 1 dấu cách (52 ký tự thô); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên 52 ký tự thô; nhập Email, Mật khẩu | Ô Họ tên chứa đủ 52 ký tự (không bị chặn ở 50) |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" (độ dài sau trim = 50) |
| 3 | Tải lại trang | Họ tên hiển thị NAME-50, không có dấu cách đầu/cuối |

## Ghi chú
Khôi phục Họ tên `Lê Minh Khoa` sau khi chạy.

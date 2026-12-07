# TC-PROF-010 — Họ tên đúng 50 ký tự (max) được chấp nhận
- **Story/AC**: US-902-AC2
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: NAME-50 trong `04-qa/test-data/long-strings.md` (50 ký tự); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dán NAME-50 vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên chứa đủ 50 ký tự, không bị cắt |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên hiển thị đủ 50 ký tự `ABCDEFGHIJ` lặp 5 lần |

## Ghi chú
Khôi phục Họ tên `Lê Minh Khoa` sau khi chạy.

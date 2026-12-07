# TC-LOG-013 — Đăng nhập
- **Story/AC**: US-001-AC1
- **Loại**: Security
- **Ưu tiên**: P2 (lý do: chạy cùng đợt bảo mật)
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Security @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
Tài khoản `qa.user01@example.com` đã tồn tại.
## Dữ liệu test
Xem `04-qa/test-data/unicode-strings.md` mục 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu, bấm "Đăng nhập" | Chuyển tới `/dashboard` |

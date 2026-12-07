# TC-LOG-008 — Đăng nhập
- **Story/AC**: US-001-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
Tài khoản `qa.user01@example.com` đã tồn tại.
## Dữ liệu test
Xem `04-qa/test-data/unicode-strings.md` mục 1.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu, bấm "Đăng nhập" | Chuyển tới `/dashboard` |

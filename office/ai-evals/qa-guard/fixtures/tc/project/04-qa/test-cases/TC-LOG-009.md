# TC-LOG-009 — Đăng nhập
- **Story/AC**: US-001-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Một phần (bước 1–2)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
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

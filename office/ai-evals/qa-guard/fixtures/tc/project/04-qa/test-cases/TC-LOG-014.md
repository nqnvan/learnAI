# TC-LOG-014 — Đăng nhập
- **Story/AC**: US-001-AC1
- **Loại**: Positive
- **Ưu tiên**: P3
- **Ứng viên automation**: Không (cần máy bán hàng thật)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Không
- **Loại automation**: N/A
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
Tài khoản `qa.user01@example.com` đã tồn tại.
## Dữ liệu test
Tên có NBSP: `Nguy{U+1EC5}n{U+00A0}An` (ký hiệu {U+XXXX}, không dán ký tự).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu, bấm "Đăng nhập" | Chuyển tới `/dashboard` |

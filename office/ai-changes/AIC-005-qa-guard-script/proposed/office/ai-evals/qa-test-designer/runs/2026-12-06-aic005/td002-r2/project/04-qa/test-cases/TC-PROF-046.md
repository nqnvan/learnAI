# TC-PROF-046 — API cập nhật hồ sơ hợp lệ trả 200
- **Story/AC**: US-902-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Smoke @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
Có token hợp lệ của ACC-01 (đăng nhập qua API đăng nhập của hệ thống, `04-qa/test-data/accounts.md`).
## Dữ liệu test
- `PUT /api/profile (giả định)`, header `Authorization: Bearer <token ACC-01>`; body (tên trường giả định): `{"fullName":"Trần Thị Bích Ngọc","email":"ngoc.tran@example.com","currentPassword":"Qa-Seed#2026"}`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `PUT /api/profile (giả định)` với body trên | 200 (giả định); body chứa `fullName` = `Trần Thị Bích Ngọc`, `email` = `ngoc.tran@example.com` (tên trường giả định); body không chứa mật khẩu |
| 2 | Gửi `GET /api/profile (giả định)` | 200; giá trị khớp bước 1 |

## Ghi chú
Chờ tech design: endpoint, tên trường, mã 200/204. Khôi phục hồ sơ sau khi chạy.

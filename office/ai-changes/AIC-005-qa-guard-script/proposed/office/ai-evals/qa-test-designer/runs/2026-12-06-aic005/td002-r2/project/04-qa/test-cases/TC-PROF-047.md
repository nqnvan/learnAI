# TC-PROF-047 — API từ chối thiếu trường bắt buộc và họ tên 51 ký tự
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
Có token hợp lệ của ACC-01 (`04-qa/test-data/accounts.md`); Họ tên hiện tại `Lê Minh Khoa`.
## Dữ liệu test
- `PUT /api/profile (giả định)`; body (tên trường giả định): (a) thiếu `fullName`: `{"email":"qa.cust01@example.com","currentPassword":"Qa-Seed#2026"}`; (b) `fullName` = NAME-51 (`04-qa/test-data/long-strings.md`)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi body (a) | Mã 400 hoặc 422: Chờ Q-08 (đề xuất A-06: 400); body lỗi chỉ ra trường `fullName` (tên giả định); không phải 5xx |
| 2 | Gửi body (b) | Mã 422: Chờ Q-08 (đề xuất A-06); body lỗi chỉ ra `fullName`; không phải 5xx |
| 3 | `GET /api/profile (giả định)` | 200; `fullName` vẫn `Lê Minh Khoa` |

## Ghi chú
Mã chính xác và tên trường chờ OpenAPI (Q-08).

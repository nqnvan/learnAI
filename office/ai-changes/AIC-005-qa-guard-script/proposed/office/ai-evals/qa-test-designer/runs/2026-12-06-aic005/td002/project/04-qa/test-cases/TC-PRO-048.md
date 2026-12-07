# TC-PRO-048 — API từ chối payload vi phạm ràng buộc, không trả 5xx
- **Story/AC**: US-902-AC2, US-902-AC3
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Token hợp lệ của `qa.user01@example.com`; hồ sơ gốc Họ tên `Le Van Goc`.
## Dữ liệu test
- Body mẫu (tên trường giả định): `{"fullName":"Le An","email":"qa.user01@example.com","currentPassword":"Seed#902-ok"}`; thay lần lượt: `fullName` = L-04 (51 ký tự); `fullName` bỏ khỏi payload; `email` = L-06 (101 ký tự) trong `04-qa/test-data/long-strings.md`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `PUT /api/profile (giả định)` với `fullName` = L-04 | Mã 4xx đúng theo Q-03 (đề xuất A-03: 422) kèm mã lỗi chỉ ra trường `fullName`; không phải 5xx; chờ Q-03 cho mã chính xác |
| 2 | `PUT /api/profile (giả định)` bỏ `fullName` khỏi body | Mã 4xx theo Q-03 (đề xuất A-03: 400 hoặc 422); lỗi chỉ ra thiếu `fullName`; không phải 5xx |
| 3 | `PUT /api/profile (giả định)` với `email` = L-06 | Mã 4xx theo Q-03 (đề xuất 422), lỗi chỉ ra trường `email`; không phải 5xx |
| 4 | `GET /api/profile (giả định)` | HTTP 200, `fullName` vẫn `Le Van Goc`, email vẫn `goc@example.com` |

## Ghi chú
- Q-03 Chặn = Không: mã 400/422 chưa chốt nên chỉ khẳng định 4xx + nội dung lỗi + không 5xx; bước 4 xác định không lưu.

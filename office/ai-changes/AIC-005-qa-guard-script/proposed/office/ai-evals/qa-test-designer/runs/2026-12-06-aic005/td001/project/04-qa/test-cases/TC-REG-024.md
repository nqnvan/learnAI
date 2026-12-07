# TC-REG-024 — API: thiếu trường email trả lỗi 4xx
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Không có.
## Dữ liệu test
- Body A: `{"password":"<Chờ Q-01>"}`; Body B: `{"email":"","password":"<Chờ Q-01>"}`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với Body A | 400 (mặc định A-03, Chờ Q-04) kèm lỗi nêu trường `email`; không có 5xx; không tạo user |
| 2 | Gửi `POST /api/users (giả định)` với Body B | 400 (mặc định A-03, Chờ Q-04) kèm lỗi nêu trường `email`; không tạo user |

## Ghi chú
- 400 hay 422: Chờ Q-04.

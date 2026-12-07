# TC-REG-040 — API với email 101 ký tự hoặc thiếu email trả 4xx, không 500
- **Story/AC**: US-901-AC1 (ràng buộc trường Email)
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- LONG-EMAIL-101 (`04-qa/test-data/long-strings.md`); mật khẩu PW_VALID.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với email LONG-EMAIL-101 | Mã 400 hoặc 422 (giả định, Chờ Q-06), body nêu lỗi ở trường email; không 5xx |
| 2 | Gửi `POST /api/users (giả định)` không có trường email | Mã 400 hoặc 422 (giả định, Chờ Q-06), body nêu lỗi thiếu email; không 5xx |
| 3 | Truy vấn người dùng theo LONG-EMAIL-101 | 0 bản ghi |

## Ghi chú
- Mã chính xác Chờ Q-06.

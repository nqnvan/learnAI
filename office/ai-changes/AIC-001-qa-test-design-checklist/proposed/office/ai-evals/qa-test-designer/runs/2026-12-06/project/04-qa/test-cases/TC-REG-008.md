# TC-REG-008 — Email trùng nhưng khác hoa/thường
- **Story/AC**: US-901-AC2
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
- Đã có tài khoản `qa.dup01@example.com`.
## Dữ liệu test
- Email: `QA.Dup01@Example.com`; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi `POST /api/users (giả định)` với email `QA.Dup01@Example.com` | Chờ Q-03 (đề xuất A-03: mã 409 và không tạo tài khoản). Bước không tính pass/fail tới khi Q-03 chốt |
| 2 | Đếm tài khoản có email không phân biệt hoa/thường bằng `qa.dup01@example.com` | Chờ Q-03 (đề xuất: vẫn 1 tài khoản) |

## Ghi chú
Phụ thuộc Q-03 (không chặn).

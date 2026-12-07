# TC-REG-004 — Email đúng 100 ký tự (biên trên) được chấp nhận
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: API
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email LS-100 chưa tồn tại.
## Dữ liệu test
- Email LS-100 (100 ký tự: 88 ký tự `a` + `@example.com`) trong `04-qa/test-data/long-strings.md`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xác nhận độ dài email LS-100 bằng `printf '%s' '<email>' \| wc -c` | Kết quả = 100 |
| 2 | Gửi `POST /api/users (giả định)` với email LS-100, mật khẩu `<PW_HOP_LE>` | Mã 201 (giả định); tài khoản được tạo |
| 3 | Truy vấn người dùng theo email LS-100 | Email lưu đủ 100 ký tự, không bị cắt |

## Ghi chú
Mã 201 giả định.

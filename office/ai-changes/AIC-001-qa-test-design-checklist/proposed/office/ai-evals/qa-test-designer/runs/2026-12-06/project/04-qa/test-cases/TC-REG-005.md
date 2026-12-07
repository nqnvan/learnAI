# TC-REG-005 — Email 101 ký tự (vượt biên) bị từ chối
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
- Không có tài khoản với email LS-101.
## Dữ liệu test
- Email LS-101 (101 ký tự: 89 ký tự `a` + `@example.com`) trong `04-qa/test-data/long-strings.md`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xác nhận độ dài email LS-101 bằng `wc -c` | Kết quả = 101 |
| 2 | Gửi `POST /api/users (giả định)` với email LS-101 | Mã 422 (giả định, Chờ Q-02: 400 hoặc 422), có thông báo lỗi tại trường email; không có 5xx |
| 3 | Truy vấn người dùng theo email LS-101 | Không có tài khoản; email không bị cắt thành 100 ký tự rồi lưu |
| 4 | Trên UI: nhập LS-101 vào trường Email, bấm "Đăng ký" | Hiện lỗi tại trường Email (hoặc ô nhập chặn ở 100 ký tự, theo thiết kế); không tạo tài khoản |

## Ghi chú
Bước 4 chấp nhận hai hành vi UI (chặn nhập / báo lỗi); chốt theo thiết kế UI khi có.

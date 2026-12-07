# TC-REG-004 — Email đúng 100 ký tự (biên max) được chấp nhận
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email EM-04 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-04 (100 ký tự) trong `04-qa/test-data/email-strings.md`: chữ `l` lặp 64 lần + `@` + chữ `d` lặp 23 lần + `.example.com`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập EM-04 vào Email; nhập mật khẩu hợp lệ (Chờ Q-01) | Ô Email giữ đủ 100 ký tự, không có lỗi |
| 2 | Bấm "Đăng ký" | Tài khoản được tạo, chuyển tới trang chào mừng; DB lưu email đủ 100 ký tự, không bị cắt |

## Ghi chú
- `POST /api/users (giả định)`.

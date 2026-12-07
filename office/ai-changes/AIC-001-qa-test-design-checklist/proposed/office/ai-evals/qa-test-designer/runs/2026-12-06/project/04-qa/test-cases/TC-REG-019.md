# TC-REG-019 — Bấm "Đăng ký" hai lần liên tiếp chỉ tạo một tài khoản (double submit)
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg19@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg19@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); Ảnh AV-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Điền đủ form, double-click nhanh nút "Đăng ký" (khoảng cách dưới 200 ms) | Nút chuyển sang trạng thái vô hiệu ngay sau lần bấm đầu; chỉ 1 request `POST /api/users (giả định)` xuất hiện trong tab Network |
| 2 | Chờ trang tải xong | Chuyển tới trang chào mừng; không hiện lỗi "Email đã được sử dụng" |
| 3 | Đếm tài khoản có email `qa.reg19@example.com` | Đúng 1 tài khoản |
| 4 | Bằng API, gửi 2 request `POST /api/users (giả định)` song song với email `qa.reg19b@example.com` | Một request trả 201 (giả định), request kia trả 409 (đề xuất A-05, Chờ Q-05); đúng 1 tài khoản `qa.reg19b@example.com` |

## Ghi chú
Bước 4 phụ thuộc Q-05 (không chặn); riêng việc chỉ có 1 tài khoản là bắt buộc dù chọn phương án nào.

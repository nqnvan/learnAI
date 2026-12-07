# TC-REG-022 — Mất mạng đúng lúc bấm "Đăng ký", gửi lại không tạo tài khoản trùng
- **Story/AC**: US-901-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Một phần (giả lập mạng bằng DevTools, bước 3 kiểm tay)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email `qa.reg22@example.com` chưa tồn tại.
## Dữ liệu test
- Email `qa.reg22@example.com`; Mật khẩu `<PW_HOP_LE>` (Chờ Q-01); không ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Điền form, bật DevTools > Network > Offline, bấm "Đăng ký" | Hiện thông báo lỗi mạng (nội dung: Chờ Q-02); giao diện không treo, nút "Đăng ký" bấm lại được; dữ liệu đã nhập còn nguyên |
| 2 | Tắt Offline, bấm "Đăng ký" lại | Chuyển trang chào mừng |
| 3 | Đếm tài khoản có email `qa.reg22@example.com` | Đúng 1 tài khoản |

## Ghi chú

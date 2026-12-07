# TC-REG-018 — Mật khẩu được che ký tự và không xuất hiện trong URL
- **Story/AC**: US-901-AC1
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có (một phần: che ký tự và URL tự động được; kiểm log máy chủ làm tay)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Security @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email EM-14 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-14 `qa.reg14@example.com`; mật khẩu: Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập mật khẩu hợp lệ (Chờ Q-01) vào ô Mật khẩu | Ô có `type="password"`, ký tự hiển thị dạng chấm, không hiện chữ rõ |
| 2 | Nhập Email `qa.reg14@example.com`, bấm "Đăng ký", xem URL trang chào mừng và tab Network | URL không chứa mật khẩu hay query `password=`; request `POST /api/users (giả định)` gửi mật khẩu trong body, không trong URL |
| 3 | Mở log ứng dụng của lần gửi vừa rồi (làm tay) | Log không chứa mật khẩu dạng rõ |

## Ghi chú
- Chỉ kiểm quan sát qua UI/DevTools, không dò quét. Không có payload tấn công nên không cần scope.md.

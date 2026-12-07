# TC-REG-018 — Mật khẩu không lộ trong URL, phản hồi và log
- **Story/AC**: US-901-AC4
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Một phần (bước 3 kiểm tay trên log)
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Security @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg18@example.com` chưa tồn tại; có quyền xem log ứng dụng của môi trường test.
## Dữ liệu test
- Email `qa.reg18@example.com`; Mật khẩu: `<PW_HOP_LE>` (Chờ Q-01). Gán `MARKER` = giá trị mật khẩu đã dùng.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở DevTools tab Network, đăng ký bằng email và `<PW_HOP_LE>` | Mật khẩu chỉ nằm trong body của `POST /api/users (giả định)`; không có trong URL hay query string của bất kỳ request nào |
| 2 | Xem response của request đăng ký | Response không chứa `MARKER` ở dạng rõ hay băm |
| 3 | Tìm `MARKER` trong log ứng dụng của thời điểm đăng ký (`grep`) | 0 kết quả khớp |

## Ghi chú
Thực thi thường (không có payload tấn công); không cần scope.md.

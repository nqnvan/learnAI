# Dữ liệu test — chuỗi dài (US-901 Email, tối đa 100 ký tự)

Quy tắc: email = phần-trước-@ + `@example.com` (12 ký tự). Mỗi khối dưới đây gồm đúng 10 ký tự `a`.

Khối 10 ký tự: `aaaaaaaaaa`

| Mã | Độ dài tổng | Phần trước @ | Email đầy đủ |
|---|---|---|---|
| LS-100 | 100 | 88 ký tự `a` (8 khối + `aaaaaaaa`) | `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@example.com` |
| LS-101 | 101 | 89 ký tự `a` (8 khối + `aaaaaaaaa`) | `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@example.com` |

Kiểm tra độ dài trước khi dùng: `printf '%s' '<email>' | wc -c` phải ra 100 (LS-100) hoặc 101 (LS-101). Nếu chuỗi dán không khớp, tạo lại bằng: `python3 -c "print('a'*88+'@example.com')"` (LS-100) và `'a'*89` (LS-101). Mỗi email mới dùng một lần (chưa đăng ký); với lần chạy lặp, đổi ký tự đầu thành `b`, `c`… giữ nguyên độ dài.

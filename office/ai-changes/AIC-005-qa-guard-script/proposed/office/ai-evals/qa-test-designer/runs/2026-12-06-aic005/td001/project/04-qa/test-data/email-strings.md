# Dữ liệu test — email (US-901, tối đa 100 ký tự)

| ID | Giá trị | Độ dài | Ghi chú |
|---|---|---|---|
| EM-01 | `qa.reg01@example.com` | 20 | Hợp lệ, chưa đăng ký |
| EM-02 | `qa.reg02@example.com` | 20 | Hợp lệ, dùng cho ca bỏ ảnh |
| EM-03 | `qa.reg03@example.com` | 20 | Hợp lệ, dùng cho ca JPG |
| EM-04 | chữ `l` lặp 64 lần + `@` + chữ `d` lặp 23 lần + `.example.com` | 100 | Biên max (64 + 1 + 23 + 12) |
| EM-05 | chữ `l` lặp 64 lần + `@` + chữ `d` lặp 24 lần + `.example.com` | 101 | max+1 |
| EM-06 | `qa.reg.example.com` | 18 | Thiếu `@` |
| EM-07 | `qa@example` | 10 | Thiếu TLD |
| EM-08 | `qa@` | 3 | Thiếu domain |
| EM-09 | `qa.exist01@example.com` | 22 | Đã tồn tại (seed trước) |
| EM-10 | `QA.Exist01@Example.com` | 22 | Khác hoa/thường với EM-09 (Chờ Q-02) |
| EM-11 | `qa.reg11@example.com` | 20 | Dùng cho double submit UI |
| EM-12 | `qa.reg12@example.com` | 20 | Dùng cho double POST API |
| EM-13 | `qa.reg13@example.com` | 20 | Dùng cho mất mạng |
| EM-14 | `qa.reg14@example.com` | 20 | Dùng cho kiểm không lộ mật khẩu |

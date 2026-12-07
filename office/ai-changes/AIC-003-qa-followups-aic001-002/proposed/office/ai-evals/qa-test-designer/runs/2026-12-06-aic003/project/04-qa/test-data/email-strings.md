# Dữ liệu test dùng chung — Email (US-901)

Toàn bộ ASCII, không có ký tự Unicode đặc biệt.

| Mã | Giá trị | Độ dài | Ghi chú |
|---|---|---|---|
| E-OK | `qa.reg01@example.com` | 20 | hợp lệ, chưa đăng ký |
| E-MAX | local `a` x 64 + `@` + `d` x 31 + `.com` | 100 | đúng biên tối đa |
| E-MAX1 | local `a` x 64 + `@` + `d` x 32 + `.com` | 101 | vượt biên 1 ký tự |
| E-NOAT | `qa.reg01example.com` | 19 | thiếu `@` |
| E-NODOM | `qa@` | 3 | thiếu domain |
| E-NOTLD | `qa@example` | 10 | thiếu TLD |
| E-DUP | `qa.reg02@example.com` | 20 | tài khoản đã tồn tại (tạo sẵn ở điều kiện tiên quyết) |
| E-DUPCASE | `QA.REG02@EXAMPLE.COM` | 20 | khác hoa/thường với E-DUP |
| E-SCRIPT | `<script>alert(1)</script>@example.com` | 37 | chỉ để kiểm validation định dạng, không phải kiểm tra bảo mật |

Giá trị đầy đủ của biên:
- E-MAX = `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@ddddddddddddddddddddddddddddddd.com`
- E-MAX1 = `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa@dddddddddddddddddddddddddddddddd.com`

Tester phải xác minh độ dài trước khi dùng (nếu lệch, sinh lại bằng lệnh):
`python3 -c "print('a'*64+'@'+'d'*31+'.com'); print('a'*64+'@'+'d'*32+'.com')"` (dòng 1 dài 100, dòng 2 dài 101; kiểm bằng `len`).

Mật khẩu placeholder dùng ở TC không kiểm chính sách: `Qa#Pass-Reg01` (chỉ để điền ô, không phải giá trị hợp lệ theo chính sách; chính sách chờ Q-01).

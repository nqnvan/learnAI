# Dữ liệu Unicode dùng chung (US-901)

Ký hiệu `{U+XXXX}` = đúng một ký tự Unicode mã XXXX (không có gạch chéo ngược). Khi nhập vào hệ thống phải chuyển ký hiệu thành ký tự thật.

## Bảng ký hiệu → nghĩa
| Ký hiệu | Nghĩa |
|---|---|
| `{U+00A0}` | NBSP (khoảng trắng không ngắt) |
| `{U+200B}` | ZWSP (zero-width space) |
| `{U+1EC5}` | chữ e có mũ và dấu ngã, dựng sẵn NFC |

## Chuỗi dùng trong TC
| ID | Chuỗi | Độ dài (ký tự) | Dùng ở |
|---|---|---|---|
| UNI-01 | `{U+00A0}{U+00A0}{U+00A0}` | 3 | TC-REG-016 (email chỉ NBSP) |
| UNI-02 | `{U+200B}{U+200B}` | 2 | TC-REG-016 (email chỉ ZWSP) |
| UNI-03 | `qa{U+200B}user@example.com` | 20 | TC-REG-024 (ZWSP giữa email) |
| UNI-04 | `avatar-Nguy{U+1EC5}n.png` | 16 | TC-REG-011 (tên file ảnh Unicode) |

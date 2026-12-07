# Dữ liệu test — Unicode (US-902)

Quy ước: mỗi ký tự đặc biệt ghi bằng ký hiệu `{U+XXXX}` (một ký hiệu = một ký tự). Khi nhập, thay ký hiệu bằng ký tự tương ứng (automation chuyển ký hiệu sang mã).

## Bảng ký hiệu → nghĩa

| Ký hiệu | Nghĩa |
|---|---|
| `{U+00A0}` | NBSP (khoảng trắng không ngắt) |
| `{U+200B}` | ZWSP (khoảng trắng độ rộng 0) |
| `{U+0302}` | dấu mũ tổ hợp (combining circumflex) |
| `{U+0303}` | dấu ngã tổ hợp (combining tilde) |
| `{U+1EC5}` | chữ ễ dựng sẵn (NFC) |
| `{U+1F600}` | emoji mặt cười |

## Chuỗi dùng cho Họ tên

| Mã | Chuỗi | Độ dài | Ghi chú |
|---|---|---|---|
| U-NBSP3 | `{U+00A0}{U+00A0}{U+00A0}` | 3 ký tự | chỉ NBSP |
| U-ZWSP3 | `{U+200B}{U+200B}{U+200B}` | 3 ký tự | chỉ ZWSP |
| U-NFC | `Nguy{U+1EC5}n` | 6 ký tự (code point) | dạng NFC |
| U-NFD | `Nguye{U+0302}{U+0303}n` | 8 code point, 6 ký tự hiển thị | dạng NFD, hiển thị giống U-NFC |
| U-EMOJI | `An{U+1F600}` | 3 ký tự | emoji không thuộc tập ký tự cho phép |

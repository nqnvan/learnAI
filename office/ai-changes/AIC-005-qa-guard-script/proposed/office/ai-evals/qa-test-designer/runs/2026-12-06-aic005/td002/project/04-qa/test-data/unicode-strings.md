# Dữ liệu Unicode dùng chung (US-902)

Mọi giá trị viết bằng escape dạng ngoặc nhọn `\u{XXXX}` (mỗi `\u{...}` là một ký tự Unicode); không có ký tự thật trong file này. Cách tạo giá trị thật khi test: chạy `python3 -c 'import re,sys; print(re.sub(r"\\u\{([0-9A-Fa-f]+)\}", lambda m: chr(int(m.group(1),16)), sys.argv[1]))' '<giá trị escape>'` rồi copy kết quả vào ô nhập.

| ID | Mô tả | Giá trị (escape) | Dùng trong |
|---|---|---|---|
| U-01 | Họ tên NFC dựng sẵn | `Nguy\u{1EC5}n V\u{0103}n An` | TC-PRO-001, 015 |
| U-02 | Họ tên NFD tổ hợp (cùng chữ với U-01) | `Nguye\u{0302}\u{0303}n Va\u{0306}n An` | TC-PRO-015 |
| U-03 | Chỉ NBSP (3 ký tự) | `\u{00A0}\u{00A0}\u{00A0}` | TC-PRO-009 |
| U-04 | Chỉ ZWSP (3 ký tự) | `\u{200B}\u{200B}\u{200B}` | TC-PRO-010 |
| U-05 | Họ tên kèm emoji | `An \u{1F600}` | TC-PRO-016 |
| U-06 | Emoji ghép ZWJ (gia đình) | `An \u{1F468}\u{200D}\u{1F469}\u{200D}\u{1F467}` | TC-PRO-016 |
| U-07 | Chữ phải-sang-trái (Ả Rập) | `\u{0645}\u{0631}\u{062D}\u{0628}\u{0627}` | TC-PRO-017 |
| U-08 | Ký tự điều khiển hướng RLO giữa hai từ | `An\u{202E}Binh` | TC-PRO-017 |
| U-09 | Chữ CJK | `\u{4E2D}\u{6587}` | TC-PRO-017 |
| U-10 | Tên tệp có chữ Việt (dùng cho PDF hợp lệ) | `h\u{1ED3}-s\u{01A1} Nguy\u{1EC5}n.pdf` | TC-PRO-035 |
| U-11 | Họ tên có dấu, `'` và `-` | `Tr\u{1EA7}n Th\u{1ECB} Ng\u{1ECD}c-Anh`; `D'Arcy` | TC-PRO-002 |
| U-12 | Họ tên có dấu, sau khi trim | `L\u{00EA} An` (nhập kèm 3 dấu cách đầu và cuối) | TC-PRO-011 |

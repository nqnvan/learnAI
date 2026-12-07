# Dữ liệu test — file ảnh đại diện (US-901)

Thư mục chứa file thật: `04-qa/test-data/avatar/` (người thực thi tạo bằng lệnh bên dưới trước khi chạy). 1 MB = 1.048.576 byte, 2 MB = 2.097.152 byte (đề xuất mặc định A-04, chờ Q-04).

| Mã | Tên file | Định dạng thật | Kích thước (byte) | Cách tạo | Dùng ở |
|---|---|---|---|---|---|
| AV-01 | `avatar-png-1mb.png` | PNG | 1.048.576 | PNG hợp lệ 600x600, thêm byte 0x00 sau chunk IEND cho đủ kích thước | TC-REG-001, 019 |
| AV-02 | `avatar-jpg-2mb-exact.jpg` | JPEG | 2.097.152 | JPEG hợp lệ, thêm byte 0x00 sau marker EOI (FFD9) cho đủ kích thước | TC-REG-009 |
| AV-03 | `avatar-jpg-2mb-plus1.jpg` | JPEG | 2.097.153 | như AV-02, thêm 1 byte | TC-REG-010 |
| AV-04 | `avatar-gif.gif` | GIF89a | khoảng 10.240 | GIF hợp lệ 100x100 | TC-REG-011 |
| AV-05 | `avatar-exe-renamed.png` | Thực thi Windows (header `MZ`, 0x4D5A) | khoảng 4.096 | đổi tên một file `.exe` thử nghiệm vô hại thành `.png` | TC-REG-012 |
| AV-06 | `avatar-empty.png` | rỗng | 0 | `: > avatar-empty.png` | TC-REG-013 |
| AV-07 | `avatar-unicode-name.png` | PNG | 5.120 | PNG hợp lệ, tên file dùng chuỗi U-FN trong `unicode-strings.md` | TC-REG-023 |

Lệnh gợi ý (macOS/Linux): `head -c <số byte> /dev/zero >> <file>` để thêm byte đệm; kiểm tra bằng `stat -f%z <file>`.

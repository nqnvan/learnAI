# Đặc tả file ảnh đại diện dùng chung (US-901)

Đặt file vào `04-qa/test-data/avatars/` trước khi chạy (tạo theo cột "Cách tạo"). 1 MB = 1.048.576 byte; 2 MB theo MiB = 2.097.152 byte (Q-04 chờ chốt, đề xuất mặc định MiB).

| ID | Tên file | Định dạng thật | Kích thước (byte) | Cách tạo |
|---|---|---|---|---|
| AV-01 | avatar-1mb.png | PNG hợp lệ | 1.048.576 | Xuất ảnh PNG từ trình chỉnh ảnh, thêm chunk `tEXt` đệm cho đủ đúng kích thước |
| AV-02 | avatar-1999999.jpg | JPG hợp lệ | 1.999.999 | Ảnh JPG hợp lệ, đệm EXIF/COM cho đủ đúng kích thước |
| AV-03 | avatar-2097152.png | PNG hợp lệ | 2.097.152 | Như AV-01 |
| AV-04 | avatar-2097153.png | PNG hợp lệ | 2.097.153 | Như AV-01 |
| AV-05 | avatar-anim.gif | GIF hợp lệ | dưới 100.000 | Xuất GIF bất kỳ |
| AV-06 | avatar-doc.pdf | PDF hợp lệ | dưới 100.000 | Xuất PDF 1 trang |
| AV-07 | fake-image.jpg | Văn bản thuần, 2 byte đầu là chữ `MZ` (không chạy được), đuôi đổi thành `.jpg` | 64 | Tạo file văn bản `MZ` + 62 ký tự `x`, đặt tên `fake-image.jpg` |
| AV-08 | empty.png | Rỗng | 0 | `touch empty.png` |
| AV-09 | AVATAR-UPPER.PNG | PNG hợp lệ, đuôi chữ hoa | dưới 100.000 | Đổi tên PNG hợp lệ |
| AV-10 | avatar-Nguy{U+1EC5}n.png | PNG hợp lệ (tên theo UNI-04 trong `unicode-strings.md`) | dưới 100.000 | Đổi tên PNG hợp lệ, chuyển ký hiệu thành ký tự thật |
| AV-11 | avatar-small.jpg | JPG hợp lệ | dưới 100.000 | Xuất JPG bất kỳ |

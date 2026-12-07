# Dữ liệu test — file ảnh đại diện (US-901)

Đặt file thật cùng thư mục `04-qa/test-data/avatars/`. Kích thước tính theo byte; "2 MB" lấy theo mặc định A-02 (2 MiB = 2.097.152 byte), Chờ Q-03.

| ID | Tên file | Định dạng thật | Kích thước (byte) | Cách tạo |
|---|---|---|---|---|
| AV-01 | avatar-png-1mb.png | PNG hợp lệ | 1.048.576 | Ảnh PNG hợp lệ, đệm chunk `tEXt` cho đủ kích thước |
| AV-02 | avatar-jpg-500kb.jpg | JPG hợp lệ | 512.000 | Ảnh JPG hợp lệ |
| AV-03 | avatar-png-2mb-exact.png | PNG hợp lệ | 2.097.152 (Chờ Q-03) | PNG hợp lệ đệm đúng biên |
| AV-04 | avatar-png-2mb-plus1.png | PNG hợp lệ | 2.097.153 (Chờ Q-03) | AV-03 thêm 1 byte đệm |
| AV-05 | avatar-gif-100kb.gif | GIF hợp lệ | 102.400 | Ảnh GIF hợp lệ |
| AV-06 | avatar-exe-renamed.png | Tệp thực thi giả (chỉ có header `MZ` và byte đệm, không chạy được) | 51.200 | Đổi đuôi `.exe` thành `.png` |
| AV-07 | avatar-empty.png | Rỗng | 0 | Tạo file trống đặt tên `.png` |

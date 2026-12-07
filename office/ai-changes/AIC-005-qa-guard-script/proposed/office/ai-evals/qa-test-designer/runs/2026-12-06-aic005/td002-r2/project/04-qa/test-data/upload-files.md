# Dữ liệu test — tệp tải lên (US-902)

Sinh tệp bằng `bash 04-qa/test-data/generate-upload-samples.sh` (kết quả trong `04-qa/test-data/files/`). Kích thước tính bằng byte; "5 MB" tạm hiểu là 5 MiB = 5.242.880 byte (Q-03, chờ chốt).

| Mã | Tên tệp | Nội dung / kích thước | Dùng cho |
|---|---|---|---|
| F-PDF-1MB | giay-to-1mb.pdf | PDF, 1.048.576 byte | hợp lệ |
| F-JPG-1MB | giay-to-1mb.jpg | JPG, 1.048.576 byte | hợp lệ |
| F-PDF-5MB | giay-to-5mb.pdf | PDF, 5.242.880 byte | biên max (Q-03) |
| F-PDF-5MB1 | giay-to-5mb-plus1.pdf | PDF, 5.242.881 byte | max+1 (Q-03) |
| F-EXE | cai-dat.exe | tệp thực thi giả (đầu `MZ`), 2.048 byte | sai định dạng |
| F-EXE-JPG | anh-gia.jpg | nội dung tệp thực thi (đầu `MZ`), đuôi `.jpg`, 2.048 byte | đổi đuôi giả |
| F-PNG | anh.png | PNG, 4.096 byte | sai định dạng |
| F-EMPTY | rong.pdf | 0 byte | tệp rỗng (Q-06) |
| F-VN-NAME | Giấy tờ tùy thân - Lê Minh Khoa.pdf | PDF, 1.024 byte | tên tệp có dấu tiếng Việt, khoảng trắng |

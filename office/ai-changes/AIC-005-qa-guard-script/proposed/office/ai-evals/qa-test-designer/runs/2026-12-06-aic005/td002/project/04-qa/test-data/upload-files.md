# Tệp mẫu và tài khoản test (US-902)

Tệp mẫu đặt trong `04-qa/test-data/files/` (người thực thi tạo theo cột "Cách tạo"; kích thước kiểm bằng `ls -l`). Giới hạn 5 MB hiểu là 5 x 1024 x 1024 = 5.242.880 byte theo đề xuất A-04 (chờ Q-04).

| ID | Tên tệp | Loại thật | Kích thước | Cách tạo |
|---|---|---|---|---|
| F-01 | `giay-to-1mb.pdf` | PDF | 1.048.576 byte | PDF hợp lệ, đệm bằng trang trống tới đúng kích thước |
| F-02 | `anh-2mb.jpg` | JPG | 2.097.152 byte | Ảnh JPEG hợp lệ |
| F-03 | `ghi-chu.txt` | Text | 1.024 byte | Văn bản thường |
| F-04 | `anh.png` | PNG | 50.000 byte | Ảnh PNG hợp lệ |
| F-05 | `fake.jpg` | Tệp thực thi (.exe) đổi đuôi | khoảng 100.000 byte | Sao chép một tệp `.exe` bất kỳ rồi đổi tên thành `fake.jpg` |
| F-06 | `bien-5mb.pdf` | PDF | 5.242.880 byte | Đệm tới đúng kích thước |
| F-07 | `vuot-5mb.pdf` | PDF | 5.242.881 byte | Như F-06, thêm 1 byte |
| F-08 | `rong.pdf` | Rỗng | 0 byte | `: > rong.pdf` |
| F-09 | tên theo U-10 trong `unicode-strings.md` | PDF | 500.000 byte | PDF hợp lệ, đặt tên bằng chuỗi đã giải escape |
| F-10 | `bao-cao_q1 (final) & copy's.pdf` | PDF | 500.000 byte | PDF hợp lệ |
| F-11 | `lon-4-9mb.jpg` | JPG | 5.138.022 byte (khoảng 4,9 MB) | Ảnh JPEG hợp lệ, dùng để hủy giữa chừng khi giả lập mạng chậm |

## Tài khoản và hồ sơ gốc (seed, không phải chính sách mật khẩu)
| Mục | Giá trị |
|---|---|
| Tài khoản | `qa.user01@example.com` |
| Mật khẩu hiện tại (seed trực tiếp vào DB) | `Seed#902-ok` |
| Họ tên gốc | `Le Van Goc` |
| Email liên hệ gốc | `goc@example.com` |
| Giấy tờ gốc | không có |
| Tài khoản phụ (khách khác) | `qa.user02@example.com`, Họ tên gốc `Pham Thi Phu`, đã seed sẵn |
| Mật khẩu sai dùng để thử | `Sai#001`, `Sai#002`, `Sai#003`... (đánh số tăng dần) |

# Dữ liệu test dùng chung — File ảnh đại diện (US-901)

Thư mục chứa file thật: `04-qa/test-data/avatars/` (tester sinh bằng lệnh dưới đây; không commit file nhị phân nặng nếu không cần). Quy ước: 2 MB = 2 MiB = 2.097.152 byte (đề xuất mặc định, chờ Q-04).

| Mã | Tên file | Loại thật | Kích thước (byte) | Dùng cho |
|---|---|---|---|---|
| F-PNG1M | `avatar-1mb.png` | PNG hợp lệ | 1.048.576 | positive |
| F-JPG1M | `avatar-1mb.jpg` | JPEG hợp lệ | 1.048.576 | positive |
| F-PNG2M | `avatar-2mb-exact.png` | PNG hợp lệ | 2.097.152 | biên chấp nhận |
| F-PNG2M1 | `avatar-2mb-plus1.png` | PNG hợp lệ | 2.097.153 | biên từ chối |
| F-GIF | `avatar.gif` | GIF thật | 50.000 | sai định dạng |
| F-FAKE | `fake-image.png` | Văn bản thuần (nội dung `not an image`) đổi đuôi `.png` | 12 | đổi đuôi giả |
| F-EMPTY | `empty.png` | Rỗng | 0 | file 0 KB (Chờ Q-05) |

Cách sinh (Python 3 + Pillow; chạy từ thư mục `avatars/`):
```python
from PIL import Image
import os
def pad(path, size):                       # đệm 0x00 sau dữ liệu ảnh tới đúng kích thước
    cur = os.path.getsize(path)
    assert cur <= size, "ảnh gốc lớn hơn kích thước đích: giảm kích thước ảnh nhiễu"
    with open(path, "ab") as f: f.write(b"\x00" * (size - cur))
noise = lambda: Image.frombytes("RGB", (256, 256), os.urandom(256*256*3))
for name, fmt, size in [("avatar-1mb.png","PNG",1048576), ("avatar-1mb.jpg","JPEG",1048576),
                        ("avatar-2mb-exact.png","PNG",2097152), ("avatar-2mb-plus1.png","PNG",2097153)]:
    noise().save(name, fmt); pad(name, size)
Image.frombytes("P", (100,100), bytes(10000)).save("avatar.gif", "GIF")
open("fake-image.png","w").write("not an image"); open("empty.png","wb").close()
```
Sau khi sinh, kiểm kích thước bằng `ls -l` (hoặc `stat -f%z` trên macOS) khớp bảng; không khớp thì không dùng để kết luận biên.
Lưu ý: ảnh nhiễu 256x256 RGB PNG có thể lớn hơn 1 MiB; nếu `assert` thất bại, dùng kích thước ảnh nhỏ hơn (ví dụ 200x200).

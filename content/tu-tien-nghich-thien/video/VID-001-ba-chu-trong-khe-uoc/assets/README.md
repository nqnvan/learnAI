# assets/ — nơi đặt file do chủ văn phòng tạo

Thư mục hiện để trống. Chủ văn phòng tự chạy prompt trên công cụ của mình (xem `../production.md` và `../prompts/prompts-full.md`) rồi đặt file vào đúng chỗ dưới đây. `build.sh` tìm file theo **tên**; đuôi file có thể là bất kỳ định dạng nào trong danh sách. Kiểm tra còn thiếu file nào: `./build.sh --check`.

| Thư mục | Đặt gì | Quy ước tên | Định dạng |
|---|---|---|---|
| `ref/` | Character sheet, style frame (chỉ để tham chiếu khi tạo ảnh, `build.sh` không dùng) | `SHEET-MT`, `SHEET-KH`, `SHEET-PC`, `SHEET-MH`, `SHEET-UC`, `SHEET-ME`, `SHEET-TC`, `SHEET-HU`, `STYLE-FRAME` | png/jpg |
| `fixed/` | Tài sản cố định | `A01-plate`, `L01-lines`, **`A01-wall`** (bức Lệ chung chuẩn), `A03-bell`, `A04-talisman`, `A05a-seal-mac`, `A05b-seal-khuat` | png, 3840x2160 với A01/L01 |
| `img/` | Ảnh từng shot | Đúng mã shot: `C01-S02.png`, `C10-S09.png`… (danh sách đầy đủ trong `edit/shots.tsv`) | png/jpg/webp, 16:9, đã upscale (≥ 2912 px ngang) |
| `clips/` | Clip AI tùy chọn (4 shot) | `C07-S02.mp4`, `C10-S08.mp4`, `C10-S09.mp4`, `C10-S11.mp4`. Có clip thì dùng clip, không có thì dùng ảnh cùng tên trong `img/` | mp4/mov, 16:9, ≥ 720p |
| `vo/` | Giọng đọc, mỗi đoạn một file | `VO_C01` … `VO_C10`, `VO_C11A`, `VO_C11B`, `VO_C11C`, `VO_C12`; tùy chọn `VO_FB1`, `VO_FB3` | wav/mp3/m4a |
| `music/` | Nhạc nền lấy từ thư viện âm thanh YouTube | `M01-hook`, `M02-mo-dau`, `M03-con-de`, `M04-chuong-the`, `M05-don-ep`, `M06-ky-khe`, `M07-dem-thu-ba`, `M08-ba-chu`, `M09-cai-gia` (đuôi .mp3 như trong `edit/music.tsv`; dùng đuôi khác thì sửa tên trong bảng đó) | mp3/wav |
| `sfx/` | Hiệu ứng âm thanh | Tên theo `edit/sfx.tsv`, ví dụ `chuong-the.wav`, `rac-kho.wav`, `vo-khien.wav` | wav/mp3 |
| `overlays/` | Lớp chữ **gắn vào cảnh** (chuyển động cùng ảnh) | Đúng mã shot: `C04-S04.png`, `C11-S04.png`, `C11-S05.png` | png trong suốt, **cùng kích thước ảnh nền** (3840x2160 với bức Lệ chung) |
| `overlays/text/` | Lớp chữ **màn hình** (thẻ tên, bảng luật, NGẦM/CHO/PHÉP, CTA) | `O01-ba-chu.png` … `O17-cta.png` (theo `edit/overlays.tsv`) | png trong suốt 1920x1080 |
| `thumbnails/` | Thumbnail | `THUMB-A.jpg`, `THUMB-B.jpg` | jpg/png 1280x720 |

Quy tắc:
- Tên file phân biệt chữ hoa/thường; không thêm dấu cách hay hậu tố kiểu `-final`, `(1)`.
- Thay một ảnh thì ghi đè file cũ cùng tên. `build.sh` tự render lại đúng shot đó.
- Không đặt vào đây ảnh, nhạc hay giọng của người khác khi chưa có quyền dùng. Không có giọng hoặc khuôn mặt người thật.
- Nếu sau này dùng giọng hoặc hình người thật, phải có văn bản đồng ý lưu ở `consent/` (dự án này hiện không cần).

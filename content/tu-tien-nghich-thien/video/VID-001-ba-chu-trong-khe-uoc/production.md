# VID-001: Ba Chữ Trong Khế Ước

| Trường | Giá trị |
|---|---|
| Từ nội dung | CNT-001 v2 (`pieces/CNT-001-ba-chu-trong-khe-uoc.md`, đã áp dụng R2-1, R2-2) — review: CR-001 vòng 2, Approved |
| Kênh | YouTube (video dài). Chưa bật kiếm tiền. Đối tượng người xem: **Không dành cho trẻ em** |
| Tỉ lệ / độ phân giải | 16:9 / 1920x1080, 30 fps, H.264 + AAC 48 kHz, âm lượng chuẩn -14 LUFS |
| Thời lượng | ~690 giây (11:30) **ước tính** = 685 giây lời kể + 8 giây flashback + 5 giây màn CTA. `[CẦN XÁC MINH bằng file giọng thật — xem mục "Đo thời lượng"]` |
| Công cụ (đề xuất, chủ văn phòng chưa chọn) | Ảnh: Midjourney (Niji 7), sửa/giữ nhân vật bằng Nano Banana Pro · Clip (tùy chọn, 4 shot): Kling · Giọng: Vbee AIVoice (dự phòng ElevenLabs) · Dựng: ffmpeg qua `build.sh` + Photopea/Canva cho lớp chữ, ghép ảnh, thumbnail |
| Quy mô | **99 shot** (C1–C12 + màn kết), trong đó **84 ảnh tạo mới**, 4 shot có thể thay bằng clip AI, 11 shot dùng tài sản cố định hoặc tái dùng ảnh. Thêm 8 character sheet, 5 tài sản cố định tạo bằng AI, 2 tài sản tự làm, 2 thumbnail |
| Trạng thái | Edited v3 — CR-002 hết 2 vòng (Changes Requested, còn lỗi nhỏ đã xử lý lại); chủ văn phòng xem thử trước khi quyết định đăng |
| Ngày | 2026-12-06 |

Các file trong gói:

| File | Dùng để |
|---|---|
| `production.md` (file này) | Kế hoạch sản xuất đầy đủ |
| `prompts/prompts-full.md` | Prompt đã ghép sẵn style và nhân vật, chỉ cần copy–paste: bản trung lập, negative, bản Midjourney, prompt chuyển động cho clip |
| `subtitles.srt` | Phụ đề tiếng Việt, 191 dòng, **mốc thời gian ước tính** |
| `edit/*.tsv` | Bảng dựng máy đọc được: đoạn, shot, lớp chữ, nhạc, SFX. Sửa thời lượng shot ở đây |
| `build.sh` + `tools/timeline.py` | Script dựng bằng ffmpeg. **Chưa chạy trên asset thật** (chưa có asset) |
| `assets/README.md`, `output/README.md` | Quy ước đặt file |

---

## 1. Đối chiếu điều kiện kiểm duyệt (CR-001)

| Điều kiện | Cách đáp ứng trong gói | Shot liên quan |
|---|---|---|
| R2-1, R2-2 áp dụng trước khi thu giọng | Đã có trong CNT-001 (dòng 227, 277). Lời đọc ở mục 7 chép từ bản đã sửa: "vỡ dưới mắt Khuất Hoành", "Hắn không biết châu từng cho trấn này thêm ba chữ." | VO_C08, VO_C10 |
| P1 — Mạc Hòa (11 tuổi): chỉ ở hậu cảnh, không cận mặt sợ hãi, không tiếp xúc thân thể với Khuất Hoành, không lên thumbnail | Token `{MH}` luôn có "small in frame, far in the background or from behind, face not detailed". Không shot nào cận mặt bé. Ở C07-S04, bé ở rất xa, nửa khuất sau khung cửa; Khuất Hoành ở tiền cảnh, giữa hai người là khoảng trống lớn. Cả 2 phương án thumbnail đều không có Mạc Hòa. Character sheet của bé chỉ vẽ nét mặt bình thường | C03-S02, C03-S03, C06-S02, C07-S04, C09-S02, C12-S07 |
| Gãy ngón tay chỉ bằng âm thanh, không máu | C07-S05 chỉ giữ máy trên mặt Khuất Hoành, ghi chú "không được có bàn tay trong khung". SFX X06/X07 dùng tiếng cành gỗ gãy, không dùng tiếng xương | C07-S05, C07-S06 |
| Ho ra máu chỉ bằng khăn tay nắm chặt | C06-S02 cận bàn tay nắm khăn, "no blood visible" | C06-S02 |
| Chết đuối chỉ kể lại | C04-S03 chỉ có người đứng trên cầu và gợn sóng, ghi rõ "nobody in the water" | C04-S03, C10-S04 |
| Phản phệ không máu | `{KH_CRACK}` = vệt sáng vàng nhạt như sứ rạn, "no blood". Negative chung có `blood, gore, open wound` | C10-S11, C11-S02, C11-S11 |
| Trán rớm đỏ rất nhẹ | C12-S04/S05: "very small faint red mark, no dripping blood" | C12-S04, C12-S05 |
| Chữ trên bức Lệ chung là lớp chữ dựng, không để AI vẽ | Prompt có "no text, no letters" kèm negative chặn chữ. Bức Lệ chung gồm tấm nền A01 **trống** (AI) và lớp dòng L01 **tự vẽ**, toàn nét bút trừu tượng, không phải chữ. Chữ đọc được (dòng 17 bản Hạ Tân ở C11, bản phủ thành ở C04) là PNG ghép trong khâu dựng | C01, C03, C04-S04, C08, C11-S04/S05, C12-S10 |
| Bức Lệ chung là tài sản hình cố định có ấn châu đỏ; dòng 17 cùng vị trí ở C1/C3/C8/C11 | Một file chuẩn `fixed/A01-wall.png` (3840x2160): ấn châu ở góc trên phải, dòng 17 ở y≈1224 px. Mọi shot thấy bức tường đều dùng hoặc ghép file này (mục 5) | Như trên |
| R2-3 — khi Khuất Hoành nhìn ấn châu, ấn ở góc trên, xa dòng 17, dòng 17 mờ | Tách làm 2 shot. C08-S07: Khuất Hoành ngẩng nhìn, bức tường nằm ngoài khung. C08-S08: POV crop từ A01-wall quanh ấn châu (x 0.73, y 0.15, zoom 2.2), dòng 17 (y 0.57) nằm **ngoài khung**. C08-S01 làm mờ bức tường sau vai hắn | C08-S01, C08-S07, C08-S08 |
| Cài cắm #5: ba chữ cuối dòng 17 mực mới hơn, thấy được nhưng không đọc được (C3) | L01: ba khối nét cuối hàng 17 dùng mực đen bóng, đậm hơn. C03-S01 lia ngang, không zoom vào dòng 17 | C03-S01 |
| Không deepfake người thật, không nhái phong cách/nhân vật của donghua đã phát hành | Nhân vật mô tả bằng đặc điểm tự đặt. Prompt không có tên studio, họa sĩ, tác phẩm hay nhân vật có thật. `--sref` chỉ dùng ảnh do kênh tự tạo. Giọng đọc là giọng có sẵn trong thư viện TTS, **không** nhân bản giọng người thật | Toàn bộ |
| Thời lượng ~11:25 `[CẦN XÁC MINH]`; nếu > 12:00 thì dùng danh sách cắt dự phòng | Mục 7.4: quy trình đo bằng `./build.sh --check`, có bảng chữ/phút từng đoạn và cảnh báo khi > 12:00 | — |
| Ghi công khai AI | Mô tả video đã có dòng công khai (CNT-001). Màn kết có thêm dòng nhỏ "Hình ảnh và giọng đọc tạo bằng AI". Khi tải lên, kiểm tra mục "Altered or synthetic content" (mục 11) | END-S01 |
| Review lại sau khi có video (mục 11 của checklist) | Bước cuối của checklist bàn giao: gửi `content-reviewer` trước khi đăng | — |

---

## 2. Công cụ đề xuất (tra ngày 2026-12-06)

Giá lấy chủ yếu từ trang tổng hợp bên thứ ba và có thể đã đổi. **Trước khi trả tiền, mở trang giá và điều khoản chính thức để xác nhận.** Văn phòng không đăng nhập, không trả phí, không nhập API key thay chủ văn phòng.

### 2a. Ảnh tĩnh

| Công cụ | Chi phí (tham khảo) | Chất lượng cho phong cách này | Quyền thương mại | Kết luận |
|---|---|---|---|---|
| **Midjourney, model Niji 7** | Basic ~10 USD/tháng, Standard ~30 USD/tháng (có chế độ Relax), Pro/Mega cao hơn; trả theo năm giảm 20% | Mạnh nhất ở mảng anime/minh họa, hợp với thủy mặc. Giữ style bằng `--sref` lấy từ ảnh chuẩn của chính kênh. Giữ nhân vật: Omni Reference (`--oref`) theo tài liệu chính thức chỉ chạy trên V7; Niji 7 có hỗ trợ không thì `[CẦN XÁC MINH]` | Gói trả phí có quyền dùng thương mại. Công ty doanh thu trên 1 triệu USD/năm phải dùng Pro/Mega. Ảnh tạo lúc dùng thử hoặc khi gói đã hết hạn không có quyền thương mại. Ảnh mặc định hiện công khai trong gallery, trừ khi bật Stealth (Pro/Mega) `[CẦN XÁC MINH]` | **Đề xuất chính.** Mua Standard 1 tháng vì cần khoảng 100 prompt x 2–3 lượt ≈ 200–300 job. Basic (~3,3 giờ GPU nhanh) có thể không đủ `[CẦN XÁC MINH]` |
| **Google Nano Banana Pro** (Gemini 3 Pro Image) | Gemini app: có hạn mức miễn phí, gói Google AI trả phí cho hạn mức cao hơn. API ~0,134 USD/ảnh 1K–2K, ~0,24 USD/ảnh 4K | Giữ nhân vật rất tốt: ghép tối đa 14 ảnh tham chiếu, giữ giống tới 5 người. Hợp để sửa ảnh, đổi tư thế, đưa nhân vật từ sheet vào nền, tạo A05b từ A05a | Mọi ảnh có watermark ẩn SynthID. Điều khoản thương mại `[CẦN XÁC MINH trong điều khoản Gemini app/Gemini API]` | **Công cụ phụ** để sửa ảnh và giữ nhân vật nhất quán |

### 2b. Clip chuyển động (tùy chọn)

Chỉ 4 shot cao trào được đề xuất làm clip: C07-S02 (sóng uy áp), C10-S08 (rút kiếm), C10-S09 (khiên đồng vỡ), C10-S11 (mạch đạo rạn). Không có clip thì `build.sh` tự dùng ảnh tĩnh + Ken Burns, video vẫn hoàn chỉnh.

| Công cụ | Chi phí (tham khảo) | Ghi chú | Quyền thương mại | Kết luận |
|---|---|---|---|---|
| **Kling** (image-to-video) | Standard: một nguồn ghi 6,99 USD tháng đầu rồi 8,80 USD/tháng, nguồn khác ghi ~10 USD/tháng; 660 credit/tháng. Clip 5 giây tốn khoảng 10–35 credit tùy chế độ, độ phân giải và model `[CẦN XÁC MINH]` | Dùng ảnh tĩnh đã duyệt làm khung đầu, nên giữ được style và nhân vật | Bản miễn phí không được dùng thương mại và có watermark. Gói trả phí có quyền thương mại, tối đa 1080p, bỏ watermark `[CẦN XÁC MINH điều khoản đầu ra]` | **Đề xuất** nếu muốn làm clip: 1 tháng Standard đủ cho 4 shot x 3 lượt |
| Hailuo (MiniMax) | Standard ~9,99–14,99 USD/tháng (các nguồn mâu thuẫn) | Tương tự, image-to-video | Bản miễn phí cấm thương mại; gói trả phí có quyền thương mại | Dự phòng |

### 2c. Giọng đọc tiếng Việt (nam trầm, giọng Nam)

Lời đọc khoảng **7.650 ký tự** (đếm từ phần lời đọc ở mục 7). Tính cả 2–3 lượt thu lại thì cần khoảng 20.000–25.000 ký tự.

| Công cụ | Chi phí (tham khảo) | Giọng Nam | Quyền thương mại | Kết luận |
|---|---|---|---|---|
| **Vbee AIVoice** | Tính theo ký tự. Bảng giá API (cập nhật 04/2025, có thể cũ): 500 đ/1.000 ký tự, mua tối thiểu 5 triệu ký tự, dùng trong 1 năm. App/web có gói khác `[CẦN XÁC MINH bảng giá hiện hành]` | Lọc được giọng theo miền Bắc/Trung/Nam để nghe thử. Là TTS làm riêng cho tiếng Việt | Nhà cung cấp quảng bá cho YouTube/TikTok, nhưng chưa tìm thấy điều khoản thương mại cụ thể `[CẦN XÁC MINH — điều khoản dịch vụ hoặc contact@vbee.ai]` | **Thử trước** |
| **ElevenLabs** | Free: không được dùng thương mại, có watermark. Starter ~5–6 USD/tháng, 30.000 credit, có giấy phép thương mại | Có hỗ trợ tiếng Việt không, Voice Library có giọng nam miền Nam tự nhiên không: `[CẦN XÁC MINH]` | Starter trở lên có quyền thương mại | **Dự phòng.** Credit Starter đủ cho cả bài kèm vài lượt thu lại |
| FPT.AI TTS | Liên hệ báo giá (1900 638 399, support@fpt.ai) | Có giọng "Nam miền Nam" theo bài giới thiệu của MISA | `[CẦN XÁC MINH]` | Dự phòng |

Cách chọn giọng: thu thử cùng hai đoạn trên 2 công cụ, gồm đoạn đầu C01 và đoạn C08 từ "Khuất Hoành cười, gật đầu" tới "Chuông im.". Chọn giọng nam trầm, giọng Nam, lạnh và chắc, không than thở, đọc tên Hán Việt rõ. **Không** dùng tính năng nhân bản giọng (voice cloning) với giọng của bất kỳ người thật nào, kể cả người đọc truyện hay YouTuber.

### 2d. Dựng, chữ, thumbnail

| Việc | Công cụ | Ghi chú |
|---|---|---|
| Dựng | **ffmpeg 9.0.2** (đã có tại `/opt/homebrew/bin/ffmpeg`) qua `build.sh` | Bản ffmpeg này **không có** `libass` và `libfreetype`, tức là không có filter `subtitles` và `drawtext`. Vì vậy mọi chữ đều làm bằng PNG, còn phụ đề mặc định tải lên YouTube dạng CC (mục 9) |
| Lớp chữ, ghép bức Lệ chung, thumbnail | Photopea (web, miễn phí) hoặc Canva | Font **Be Vietnam Pro** (Google Fonts, giấy phép SIL OFL, hỗ trợ đủ dấu tiếng Việt). Chữ kiểu thư pháp, nếu dùng, cũng phải là font OFL có đủ dấu |
| Nhạc, SFX | Thư viện âm thanh YouTube (Audio Library) | Mục 8 |

**Phương án mặc định, rẻ và nhanh:** Midjourney Standard 1 tháng (~30 USD) + Vbee hoặc ElevenLabs Starter (~6 USD), không làm clip, dựng bằng `build.sh` → khoảng **35–40 USD**. Nếu thêm 4 clip Kling thì cộng khoảng 7–10 USD. Mức tối thiểu là Midjourney Basic + ElevenLabs Starter (~16 USD), nhưng có rủi ro thiếu lượt tạo ảnh. `[CẦN XÁC MINH giá tại thời điểm mua]`

---

## 3. Thông số

| Mục | Giá trị |
|---|---|
| Khung xuất | 1920x1080, 16:9, 30 fps, yuv420p, H.264 CRF 18 preset slow, AAC 192 kbps, `+faststart` |
| Ảnh nguồn | Tạo ở 16:9, ảnh gốc Midjourney ~1456x816, **upscale x2 trở lên (≥ 2912x1638)**. `build.sh` phóng ảnh lên 3840x2160 rồi Ken Burns ra 1920x1080 |
| Tài sản cố định | 3840x2160 (A01, L01, lớp chữ gắn vào cảnh) |
| Clip | MP4 16:9, ≥ 720p (nên 1080p), 5 giây; ngắn hơn shot thì giữ khung cuối |
| Giọng | WAV 48 kHz hoặc MP3 ≥ 192 kbps, mono hoặc stereo, mỗi đoạn một file (mục 7) |
| Âm lượng | Trộn xong chuẩn hóa -14 LUFS, đỉnh -1,5 dBTP. Nhạc nền tự hạ khi có giọng (sidechain) |
| Vùng an toàn | Phụ đề nằm ở 1/5 dưới khung. Lớp chữ dựng đặt ở 2/3 trên hoặc góc trên |

---

## 4. Style bible

### 4.1 Phong cách
Anime/donghua 2D pha **thủy mặc cổ phong**, thêm chút **điện ảnh hiện đại**: độ sâu trường ảnh nông, ánh sáng có khối, hạt phim nhẹ, bố cục màn ảnh rộng. Nhân vật dùng nét sạch, đổ bóng cel mềm. Nền vẽ kiểu thủy mặc loang trên giấy Xuyến. Đỏ son chỉ dùng cho điểm nhấn có chủ đích: ấn châu, ba chữ dòng 17, sợi chỉ đỏ C12.

Đoạn chuyện con dê (C03-S04 đến S06) dùng **phong cách phụ "tranh vui"**: nét mực phóng, nền sepia, màu nước pastel phẳng. Mục đích là để người xem nhận ra ngay khi đoạn này quay lại ở flashback C11.

Cấm: tên studio, họa sĩ, tác phẩm, nhân vật có thật trong prompt; dùng ảnh chụp từ donghua/phim đã phát hành làm tham chiếu; chữ do AI vẽ trong hình.

### 4.2 Bảng màu

| Vai trò | Màu | Hex |
|---|---|---|
| Mực (đường nét, bóng tối) | Đen mực | `#1B1B1F` |
| Giấy (nền sáng) | Be giấy Xuyến | `#E9E1CF` |
| Màu nền chủ đạo | Xanh ngọc xám (celadon) | `#7F9C8E` |
| Kim loại, Chuông Thệ, Đồng Thuẫn phù | Đồng cũ | `#A9773A` |
| Điểm nhấn hiếm (ấn châu, ba chữ) | Đỏ son | `#B8322A` |
| Đêm | Xanh ánh trăng | `#3D5A80` |
| Đèn dầu, nến | Hổ phách | `#E0A458` |
| Khuất Hoành | Trắng bạc | `#F2F2EE` |
| Phản phệ | Vàng sứ rạn | `#F3D98B` |
| Đường chủ Úc | Xanh mực thẫm | `#24344D` |

### 4.3 Ánh sáng theo cảnh (color script)

| Cảnh | Ánh sáng, tông |
|---|---|
| C1 | Nến, hổ phách trên nền đen mực, tương phản cao (fx `warm`) |
| C2–C3 | Ban trưa: nắng xiên qua cửa, bụi trong nắng, be giấy và celadon. Tranh vui: sepia ấm |
| C4 | Chiều hổ phách, sau đó chợ đêm với đèn lồng hổ phách trên nền xanh đêm |
| C5–C6 | Đêm lạnh: lửa cam ở rất xa; buồng tối chỉ một ngọn đèn nhỏ |
| C7 | Trời âm u trắng xám. Áo trắng Khuất Hoành là vật sáng nhất khung |
| C8 | Nội thất đông người, tia sáng có bụi. Chuông đồng là điểm nhấn |
| C9 | Hoàng hôn rồi đêm, đèn dầu |
| C10 | Trăng xanh đối với đèn dầu hổ phách; khiên đồng bùng sáng; vệt rạn vàng sứ |
| C11 | Đêm, hào quang xanh mực của lão Úc; dòng 17 sáng đỏ son |
| C12 | Đuốc cam trên nền đêm, rồi bình minh celadon nhạt |

### 4.4 Chuỗi style dùng chung

`{S}` — style chính (đặt đầu mọi prompt):
```text
2D anime donghua illustration fused with Chinese ink-wash painting, clean confident linework with slight brush-pressure variation, soft cel shading, ink-wash painted backgrounds on textured xuan rice paper, muted desaturated palette of ink black, rice-paper beige, celadon grey-green and aged bronze, sparing seal-red accents, cinematic lighting, shallow depth of field, subtle film grain, modern widescreen composition
```
`{SC}` — style phụ "tranh vui" (chỉ dùng cho C03-S04 đến S06 và sheet lão Hứa):
```text
lighthearted hand-drawn ink comic illustration, loose playful brush lines, warm sepia rice-paper background, flat pastel watercolor washes, exaggerated cheerful expressions, simple composition
```
Đuôi mọi prompt: `no text, no letters, 16:9`

Negative chung (dán vào ô negative nếu công cụ có):
```text
text, letters, words, readable characters, calligraphy, Chinese characters, kanji, subtitles, watermark, signature, logo, blood, gore, open wound, injury close-up, extra fingers, malformed hands, extra limbs, deformed face, photorealistic, 3d render, plastic CGI look, chibi, neon colors, modern clothing, nsfw, revealing clothing, cropped head
```

### 4.5 Tham số theo công cụ

| Công cụ | Cách dùng prompt trung lập |
|---|---|
| Midjourney | Thêm `--ar 16:9 --niji 7 --no text, letters, calligraphy, watermark, signature, blood, gore, photorealistic, 3d render`. Bước B2: chọn 1 ảnh "style frame" ưng nhất (gợi ý C10-S01) rồi thêm `--sref <URL ảnh đó>` vào mọi prompt. Giữ nhân vật: thử `--oref <URL sheet> --ow 100` trên Niji 7; nếu không chạy thì tạo bằng V7 (`--v 7 --oref …`) hoặc sửa nhân vật bằng Nano Banana Pro `[CẦN XÁC MINH khả năng tương thích]`. `--stylize` thử 100–250; `--seed` cố định cho các shot cùng cảnh |
| Nano Banana Pro (Gemini) | Dán prompt dạng câu văn, đính kèm ảnh: style frame + sheet nhân vật có mặt trong shot. Viết thêm "Do not render any text, letters or writing. Aspect ratio 16:9." Công cụ này không có ô negative: nêu điều cần tránh ngay trong câu |
| Ideogram, Leonardo, Flux… | Dán prompt trung lập vào ô prompt, negative vào ô negative, chọn 16:9 và preset anime/illustration nếu có |
| Kling (clip) | Chế độ image-to-video. Khung đầu là ảnh tĩnh đã duyệt của shot, dài 5 giây, 16:9. Prompt chuyển động nằm trong `prompts/prompts-full.md`. Nếu có ô negative thì dán `blood, gore, text, morphing face, extra limbs, style change, photorealistic` |

---

## 5. Character sheet và tài sản cố định

### 5.1 Nhân vật (token dùng trong prompt)

| Token | Nhân vật | Mô tả cố định | Biến đổi theo truyện (liên tục) | File sheet |
|---|---|---|---|---|
| `{MT}` | Mạc Tư | 24 tuổi, gầy, mắt nâu sẫm bình thản và sắc, búi tóc thấp cài trâm gỗ, hai lọn tóc mai; áo vải gai xanh chàm bạc màu, đai nâu sẫm; vết mực ở ngón tay phải và cổ tay áo | **Từ C07-S06:** tay trái nẹp tre và băng trắng hai ngón (`{MT_HAND}`), giữ tới hết phim. **Từ C12-S04:** vết đỏ rất nhỏ trên trán | `assets/ref/SHEET-MT.png` |
| `{KH}` | Khuất Hoành | 26 tuổi, cao, thanh lịch, da trắng sứ, mắt hẹp điềm tĩnh, nụ cười lịch sự nhạt; tóc đen dài buộc nửa đầu với tiểu quan bạc; áo trắng nhiều lớp thêu mây bạc; ngọc bội xanh nhạt; hào quang trắng bạc mờ | **Từ C10-S11:** vệt rạn sáng vàng như sứ nứt (`{KH_CRACK}`), không máu. **C11-S11:** vệt tắt thành xám, mất hào quang | `SHEET-KH.png` |
| `{PC}` | Phùng Cửu | ~45 tuổi, thấp đậm, vai rộng, hàm vuông, râu ngắn tỉa gọn, mày rậm; áo quản sự nâu than, bao cổ tay da, mũ vải đen; kiếm vỏ đen trơn bên hông trái | C10-S13: kiếm rơi dưới đất. C11-S12: tay bị trói | `SHEET-PC.png` |
| `{MH}` | Mạc Hòa | 11 tuổi, nhỏ, hai búi tết buộc dây đỏ bạc màu, áo vải nâu nhạt có miếng vá. **Luôn nhỏ trong khung, ở xa hoặc quay lưng; không cận mặt; không lên thumbnail** | — | `SHEET-MH.png` (chỉ toàn thân chính diện với nét mặt bình thường, sau lưng, nghiêng) |
| `{UC}` | Đường chủ Úc | ~70 tuổi, gầy, thẳng lưng, râu trắng dài, mắt sâu nghiêm; quan phục xanh mực, bổ tử vuông trơn hoa văn cán cân trừu tượng (không chữ), mũ quan đen; hào quang xanh thẫm | Thường cầm sổ dày | `SHEET-UC.png` |
| `{ME}` | Mẹ Mạc Tư | ~50 tuổi, yếu, tóc điểm bạc búi thấp, áo tối sờn, khăn choàng bạc màu; mặt phần lớn trong bóng tối | Không bao giờ thấy máu, chỉ thấy tay nắm chặt khăn | `SHEET-ME.png` |
| `{TC}` | Tống Cương | ~22 tuổi, áo vải gai thô, băng tang trắng buộc bắp tay, mắt đỏ, hàm nghiến | C12: tay nắm hòn đá | `SHEET-TC.png` |
| `{HU}` | Lão Hứa (chỉ trong tranh vui) | Ông già mập vui tính, đầu hói, chỏm tóc trắng, áo nông dân; đi cùng con dê trắng tinh nghịch | Vẽ theo `{SC}` | `SHEET-HU.png` |

Token bối cảnh: `{HALL}` Lập Thệ Đường, `{WALL}` bức Lệ chung (khi thấy trong nền), `{BELL}` Chuông Thệ, `{TAL}` Đồng Thuẫn phù, `{TOWN}` trấn Hạ Tân, `{FIELD}` ruộng tổ, `{YARD}` sân nhà họ Mạc. Nội dung tiếng Anh của từng token có trong `prompts/prompts-full.md` (đã ghép sẵn).

Quy trình giữ nhất quán:
1. Tạo sheet nhân vật. Chọn 1 bản, lưu vào `assets/ref/`.
2. Mỗi shot có nhân vật: đính kèm sheet làm tham chiếu (`--oref` trên Midjourney, ảnh tham chiếu trên Nano Banana Pro).
3. Duyệt nhanh theo bảng liên tục ở trên: tay băng, áo trắng sạch hay đã rạn, kiếm còn hay mất.

### 5.2 Tài sản cố định

| ID | File | Mô tả | Cách làm |
|---|---|---|---|
| A01 | `assets/fixed/A01-plate.png` | Tấm nền bức Lệ chung: khung gỗ tối trên tường vữa, giấy cũ ố vàng **trống**, ấn châu đỏ vuông (hoa văn hình học, không chữ) ở **góc trên phải**; chụp chính diện, sáng đều | AI (prompt trong `prompts-full.md`), sau đó căn thẳng và upscale lên 3840x2160 |
| L01 | `assets/fixed/L01-lines.png` | Lớp dòng (PNG trong suốt 3840x2160): **32 hàng nét bút lông trừu tượng** màu xám đen, **không phải chữ**. Hàng 1 bắt đầu ở y≈520 px, mỗi hàng cách 44 px, nên **hàng 17 nằm ở y≈1224 px**. Ba khối nét cuối hàng 17 (x≈2300–3000) vẽ bằng mực đen bóng, đậm và "mới" hơn các hàng khác. Ấn châu ở vùng x≈2700–2980, y≈180–460, cách dòng 17 khoảng 760 px | **Tự vẽ** trong Photopea bằng brush, không dùng AI |
| A01W | `assets/fixed/A01-wall.png` | A01-plate + L01 gộp thành một file. **Đây là bức Lệ chung chuẩn** dùng ở C01, C03, C08, C11, C12 | Photopea: gộp lớp, xuất PNG |
| T17-HT | `assets/overlays/C11-S04.png` (copy thành `C11-S05.png`) | Lớp chữ gắn vào cảnh, 3840x2160 trong suốt. Một miếng giấy cùng màu che hàng 17, trên đó là chữ thật **"Hại: gồm tự tay, sai khiến, NGẦM CHO PHÉP."** Ba chữ cuối màu đỏ son, có vầng sáng (outer glow) | Photopea, căn đúng toạ độ hàng 17 |
| T17-PT | `assets/overlays/C04-S04.png` | Chữ **"Hại: gồm tự tay, sai khiến."** đặt đúng vào một hàng kẻ trên tờ giấy của ảnh C04-S04 (cùng kích thước ảnh sau upscale) | Photopea |
| A03 | `assets/fixed/A03-bell.png` | Chuông Thệ | AI |
| A04 | `assets/fixed/A04-talisman.png` | Đồng Thuẫn phù, dùng làm ảnh tham chiếu cho C04-S06 và C09-S01 | AI |
| A05a | `assets/fixed/A05a-seal-mac.png` | Ấn tổ họ Mạc: vòng sáng xanh ngọc dưới đất, biểu tượng bông lúa cuộn quanh gợn suối | AI |
| A05b | `assets/fixed/A05b-seal-khuat.png` | Ấn tổ đã đổi chủ: **cùng bố cục** với A05a, biểu tượng cành tùng trên trăng khuyết, ánh bạc lạnh | Sửa từ A05a (Nano Banana Pro hoặc vary region/inpaint) để giữ nguyên bố cục |

Các shot thấy bức tường trong nền và cần **ghép A01-wall** (Photopea → Free Transform/Perspective, làm mờ theo độ sâu, chỉnh màu theo cảnh): C01-S03, C02-S02, C03-S01 (ghép phẳng, chính diện, **không** mờ), C08-S01 (mờ khoảng 6 px để dòng 17 không đọc được), C11-S10, C12-S10. Các shot C01-S01, C08-S08, C11-S04, C11-S05 dùng thẳng `fixed/A01-wall.png`; `build.sh` tự crop, zoom và chỉnh màu.

---

## 6. Storyboard / shot list

Mốc thời gian là **ước tính** theo CNT-001. Khi có giọng thật, `build.sh` tự co giãn mọi shot trong từng đoạn theo độ dài file giọng của đoạn đó. Cột "Máy quay" là chuyển động Ken Burns do `build.sh` tạo; mã chuyển động và fx nằm trong `edit/shots.tsv`.

Mã fx: `in`/`out` = mờ vào/ra 0,6 giây; `fb` = flashback (giảm màu, vignette); `warm` = ánh nến; `night` = tối, xanh.

#### Cảnh 1 — Hook (0:00–0:22, 22 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C01-S01 | 0:00–0:06 (6s) | Bức Lệ chung (A01) trong ánh nến, lướt qua các hàng nét mực không đọc được. Nguồn: Tài sản cố định `fixed/A01-wall`. | Lia phải chậm; fx: warm+in | Có người báo thù bằng kiếm… bằng độc. | — | Drone tối nổi lên; tiếng nến lách tách |
| C01-S02 | 0:06–0:11 (5s) | Tranh thủy mặc: thanh kiếm và lọ độc tan vào mực. Nguồn: `assets/img/C01-S02.png`. | Ken Burns: đẩy vào chậm | Mạc Tư báo thù bằng ba chữ… | — | Drone |
| C01-S03 | 0:11–0:17 (6s) | Người áo trắng (Khuất Hoành) cúi ký trước bức tường, mặt khuất. GHÉP A01 vào vùng bức tường. Nguồn: `assets/img/C01-S03.png`. | Ken Burns: đẩy vào chậm; fx: warm | …dòng thứ mười bảy… bốn mươi năm. | — | Drone; tiếng bút lông sột soạt |
| C01-S04 | 0:17–0:22 (5s) | Cận tay áo lụa trắng và ngòi bút ký, chữ ký bị tay áo che. Nguồn: `assets/img/C01-S04.png`. | Ken Burns: lùi ra chậm; fx: warm+out | Hắn không cần viết thêm… mà ký tên. | BA CHỮ (O01) | Drone tắt dần, hit trầm khi hiện BA CHỮ |

#### Cảnh 2 — Lời đề nghị và luật ấn tổ (0:22–1:35, 73 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C02-S01 | 0:22–0:29 (7s) | Toàn cảnh trấn Hạ Tân ban trưa. Nguồn: `assets/img/C02-S01.png`. | Lia trái chậm; fx: in | Trấn Hạ Tân, Lập Thệ Đường. | — | Nhạc nền nhẹ, bí ẩn; gió, tiếng chợ xa |
| C02-S02 | 0:29–0:36 (7s) | Nội thất Lập Thệ Đường; Mạc Tư viết ở bàn góc trái; bức tường hậu cảnh mờ (GHÉP A01). Nguồn: `assets/img/C02-S02.png`. | Ken Burns: đẩy vào chậm | Mạc Tư, hai mươi bốn tuổi… | Thẻ tên Mạc Tư (O02) + dải cảnh giới (O03) | Tiếng bút, tiếng người khẽ |
| C02-S03 | 0:36–0:43 (7s) | Phùng Cửu ngồi xuống đối diện, áp đảo. Nguồn: `assets/img/C02-S03.png`. | Ken Burns: đẩy vào chậm | Trưa nay… Phùng Cửu… Trúc Mạch sơ kỳ. | Thẻ tên Phùng Cửu (O04) | Ghế gỗ kẽo kẹt |
| C02-S04 | 0:43–0:49 (6s) | Qua vai Phùng Cửu: túi linh thạch nhỏ đặt lên bàn. Nguồn: `assets/img/C02-S04.png`. | Gần như tĩnh (zoom 1.03) | — Thiếu chủ nhà ta mua… Hai mươi linh thạch. | — | Tiếng túi đá chạm bàn |
| C02-S05 | 0:49–0:58 (9s) | Ruộng tổ họ Mạc, mắt suối linh phát sáng. Nguồn: `assets/img/C02-S05.png`. | Lia phải chậm | Một phần mười giá chợ… phá Ngưng Đan. | — | Nước suối róc rách, chuông gió |
| C02-S06 | 0:58–1:12 (14s) | Mặt cắt dưới đất: ấn tổ họ Mạc (A05a) phát sáng giữa rễ. Nguồn: Tài sản cố định `fixed/A05a-seal-mac`. | Ken Burns: đẩy vào chậm | Sao không cướp?… nơi đất nằm. Chủ cũ chết trước… | Khung LUẬT RIÊNG (O05) | Âm trầm ngân, nhịp tim chậm |
| C02-S07 | 1:12–1:20 (8s) | Cùng ruộng ấy hóa bãi đất khô nứt nẻ (hình giả định, nhạt màu). Nguồn: `assets/img/C02-S07.png`. | Ken Burns: lùi ra chậm | Cướp hay giết… Nó chỉ hỏi ai ký. | (O05 còn) | Gió khô |
| C02-S08 | 1:20–1:25 (5s) | Cận Mạc Tư, bình thản từ chối. Nguồn: `assets/img/C02-S08.png`. | Gần như tĩnh (zoom 1.03) | — Không bán. | — | Im, chỉ còn tiếng nền |
| C02-S09 | 1:25–1:35 (10s) | Phùng Cửu đứng dậy, liếc lên bức tường cũ (tường mờ, nằm ngoài vùng nét). Nguồn: `assets/img/C02-S09.png`. | Lia lên chậm | Phùng Cửu đứng dậy… nên thấy vinh hạnh. | — | Bước chân nặng |

#### Cảnh 3 — Bức tường, con dê và Chuông Thệ (1:35–2:56, 81 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C03-S01 | 1:35–1:45 (10s) | Bức Lệ chung chính diện (GHÉP A01 + lớp dòng L01): ấn châu đỏ góc trên phải; dòng 17 ba khối cuối mực đậm hơn — thấy được, không đọc được. Lưng Mạc Tư tiền cảnh trái. KHÔNG zoom vào dòng 17. Nguồn: `assets/img/C03-S01.png`. *Ghi chú: Ảnh nền AI chỉ dùng cho tiền cảnh + tường trống; bức tường thay bằng A01-wall (ghép phẳng, chính diện).* | Lia phải chậm | (dẫn cảnh) Mạc Hòa, em gái hắn… | — | Không khí tĩnh, bụi bay trong nắng |
| C03-S02 | 1:45–1:52 (7s) | Mạc Hòa (trung cảnh xa, nét mặt bình thường) xách giỏ cơm bước vào cửa. Nguồn: `assets/img/C03-S02.png`. | Ken Burns: đẩy vào chậm | — Tờ giấy cũ ấy là gì? | — | Bước chân nhỏ |
| C03-S03 | 1:52–2:03 (11s) | Hai anh em từ phía sau, nhìn lên bức tường (tường mờ). Nguồn: `assets/img/C03-S03.png`. | Lia phải chậm | — Lệ chung… không theo ý. | "Lời thề trói người theo CHỮ, không theo Ý." (O06) | Nhạc nền nhẹ |
| C03-S04 | 2:03–2:10 (7s) | TRANH VUI: lão Hứa giơ tay thề bên hàng rào vườn đào. Nguồn: `assets/img/C03-S04.png`. | Ken Burns: đẩy vào chậm | Hắn kể chuyện lão Hứa… vườn đào nhà bên. | — | Chuyển nhạc vui (pizzicato) |
| C03-S05 | 2:10–2:19 (9s) | TRANH VUI: lão Hứa ngồi ghế đẩu cắn hạt dưa, con dê ăn trụi vườn đào. Nguồn: `assets/img/C03-S05.png`. | Lia phải chậm | Lão không đụng một cành… hoặc sai khiến. | — | Tiếng dê kêu, cắn hạt dưa |
| C03-S06 | 2:19–2:29 (10s) | TRANH VUI: cả trấn cười; quan sai của châu thêm ba nét mực lên bản Lệ chung (không đọc được). Nguồn: `assets/img/C03-S06.png`. | Ken Burns: lùi ra chậm | Cả trấn cười ba tháng… cũng là hại. | — | Tiếng cười đám đông nhỏ; nhạc vui kết |
| C03-S07 | 2:29–2:37 (8s) | Chuông Thệ (A03) phủ bụi dưới mái. Nguồn: Tài sản cố định `fixed/A03-bell`. | Ken Burns: đẩy vào chậm | Mạc Hòa chỉ quả chuông… nó kêu ngay. | — | Về lại nhạc bí ẩn; tiếng chuông mơ hồ |
| C03-S08 | 2:37–2:46 (9s) | Thủy mặc tượng trưng: chuông ngân thành vòng sóng mực, bóng một lão quan bay tới từ xa. Nguồn: `assets/img/C03-S08.png`. | Ken Burns: lùi ra chậm | Phạm thề… trước khi tiếng chuông tắt. | — | Chuông ngân dài (SFX) |
| C03-S09 | 2:46–2:56 (10s) | Thủy mặc tượng trưng: hai bóng người, mạch sáng bên trong một người rạn như sứ (không máu). Nguồn: `assets/img/C03-S09.png`. | Gần như tĩnh (zoom 1.03) | Người phạm thề… trả càng nặng. | Bảng phản phệ (O07) | Âm trầm, rạn nứt nhẹ |

#### Cảnh 4 — Tờ khế của lão Tống, lá phù màu đồng (2:56–3:47, 51 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C04-S01 | 2:56–3:06 (10s) | Buổi chiều, Tống Cương (băng tang trắng) đặt bản sao tờ khế lên bàn. Nguồn: `assets/img/C04-S01.png`. | Ken Burns: đẩy vào chậm | Chiều, Tống Cương… | — | Nhạc căng nhẹ |
| C04-S02 | 3:06–3:13 (7s) | Cận Tống Cương nói, đau và giận. Nguồn: `assets/img/C04-S02.png`. | Gần như tĩnh (zoom 1.03) | — Năm ngoái cha tôi… chết đuối. | — | — |
| C04-S03 | 3:13–3:21 (8s) | Ký ức: người áo trắng đứng trên cầu đá nhìn xuống dòng sông tối, chỉ thấy gợn sóng (không thấy người chết đuối). Nguồn: `assets/img/C04-S03.png`. | Lia trái chậm | Có người thấy hắn đứng trên cầu… kẽ hở nào không? | — | Nước chảy, gió |
| C04-S04 | 3:21–3:30 (9s) | Cận bản sao Lệ chung phủ thành trên bàn; dòng chữ đọc được đặt bằng lớp chữ ghép (overlay C04-S04). Nguồn: `assets/img/C04-S04.png`. *Ghi chú: Overlay cảnh assets/overlays/C04-S04.png: chữ "Hại: gồm tự tay, sai khiến." đặt đúng vào một hàng kẻ trên giấy.* | Ken Burns: đẩy vào chậm | Mạc Tư lật sang… "Hại: gồm tự tay, sai khiến." | Nhãn "Lệ chung phủ Tùng Lĩnh — dòng 17" (O08) + chữ trên giấy (overlay cảnh) | Giấy lật |
| C04-S05 | 3:30–3:36 (6s) | Cận ngòi bút lông dừng lơ lửng, giọt mực sắp rơi. Nguồn: `assets/img/C04-S05.png`. | Gần như tĩnh (zoom 1.03) | Ngòi bút hắn dừng… Khế đúng luật phủ thành. | — | Nhạc dừng 1 nhịp |
| C04-S06 | 3:36–3:47 (11s) | Sạp bùa đầu chợ ban đêm, Mạc Tư đứng lâu trước lá Đồng Thuẫn phù (A04). Nguồn: `assets/img/C04-S06.png`. | Ken Burns: đẩy vào chậm | Tối đó, ở sạp bùa… ba mươi linh thạch. | "Đồng Thuẫn phù — đỡ 1 đòn Trúc Mạch — 30 linh thạch" (O09) | Chợ đêm xa |

#### Cảnh 5 — Dồn ép 1: mất vụ, mất kế sinh nhai (3:47–4:21, 34 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C05-S01 | 3:47–3:56 (9s) | Ruộng linh mễ cháy trong đêm, nhìn từ xa, không thấy người. Nguồn: `assets/img/C05-S01.png`. | Ken Burns: đẩy vào chậm; fx: night | Hắn không bán… không giữ lúa. | "Ấn tổ giữ đất. Không giữ lúa." (O10) | Lửa lách tách, gió |
| C05-S02 | 3:56–4:04 (8s) | Bàn khế bị lật, mực loang trên nền; chỉ thấy giày và tay Phùng Cửu phủi bụi. Nguồn: `assets/img/C05-S02.png`. | Lia xuống chậm | Sáng hôm sau… "Trượt chân." | — | Tiếng bàn đổ (SFX) |
| C05-S03 | 4:04–4:10 (6s) | Chỗ trống trước bàn họ Mạc; người khác né tránh. Nguồn: `assets/img/C05-S03.png`. | Gần như tĩnh (zoom 1.03) | Không ai dám ngồi… | — | Tiếng xì xào |
| C05-S04 | 4:10–4:21 (11s) | Đường chủ Úc ở bàn cao, cúi đọc sổ, không ngẩng lên; Mạc Tư nhỏ phía trước. Nguồn: `assets/img/C05-S04.png`. | Ken Burns: đẩy vào chậm | Hắn tìm đường chủ Úc… không có gì để xét. | Thẻ tên Đường chủ Úc (O11) | Lật sổ |

#### Cảnh 6 — Dồn ép 2: thuốc của mẹ (4:21–4:49, 28 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C06-S01 | 4:21–4:29 (8s) | Dược đường của người trong trấn (biển gỗ trơn, KHÔNG có biển Khuất gia); tiểu nhị liếc ra cửa, ngoài cửa là bóng người đứng canh. Nguồn: `assets/img/C06-S01.png`. | Lia phải chậm | Mẹ hắn ho đã hai năm… hết thuốc. | — | Tiếng ho xa |
| C06-S02 | 4:29–4:36 (7s) | Buồng tối, đèn nhỏ; mẹ trên giường, chỉ thấy tay nắm chặt khăn (KHÔNG thấy máu); Mạc Hòa ngồi quay lưng ở hậu cảnh. Nguồn: `assets/img/C06-S02.png`. | Ken Burns: đẩy vào chậm | Đêm thứ tám… không dám khóc thành tiếng. | — | Tiếng ho; nhạc buồn thấp |
| C06-S03 | 4:36–4:42 (6s) | Đầu trấn ban đêm, hai bóng người canh dưới đèn lồng. Nguồn: `assets/img/C06-S03.png`. | Lia trái chậm; fx: night | Hai đầu trấn đều có người canh. | — | Côn trùng đêm |
| C06-S04 | 4:42–4:49 (7s) | Cận ngón tay Mạc Tư gõ mặt bàn lúc rạng sáng, đèn sắp tàn. Nguồn: `assets/img/C06-S04.png`. | Ken Burns: đẩy vào chậm | Mạc Tư thức đến sáng… ba mươi thì dừng. | — | Tiếng gõ đều, dừng |

#### Cảnh 7 — Dồn ép 3: Khuất Hoành tự đến (4:49–5:43, 54 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C07-S01 | 4:49–4:56 (7s) | Khuất Hoành áo trắng bước qua cổng sân, góc thấp. Nguồn: `assets/img/C07-S01.png`. | Ken Burns: đẩy vào chậm | Ngày thứ mười… nói to. | Thẻ tên Khuất Hoành (O12) | Gió; bước chân nhẹ |
| C07-S02 | 4:56–5:03 (7s) | [CLIP tùy chọn] Sóng uy áp làm bụi lá dạt ra; đầu gối Mạc Tư chạm đất. Nguồn: Clip `assets/clips/C07-S02.mp4` hoặc ảnh `assets/img/C07-S02.png`. | Clip AI 5s (dự phòng: Ken Burns: lùi ra chậm) | Uy áp Trúc Mạch đỉnh… nền đất. | — | Whoosh trầm + thịch |
| C07-S03 | 5:03–5:11 (8s) | Trung cảnh Khuất Hoành nhìn xuống, mỉm cười nhạt. Nguồn: `assets/img/C07-S03.png`. | Gần như tĩnh (zoom 1.03) | — Ta không giết ngươi… đụng tới. | — | Nhạc nén |
| C07-S04 | 5:11–5:17 (6s) | Toàn sân: Khuất Hoành tiền cảnh liếc về cửa bếp; Mạc Hòa RẤT XA ở hậu cảnh, nửa khuất sau khung cửa, mặt không rõ; không có tiếp xúc. Nguồn: `assets/img/C07-S04.png`. *Ghi chú: P1: Mạc Hòa chỉ ở hậu cảnh, không cận mặt, không tiếp xúc.* | Lia phải chậm | Hắn liếc sang Mạc Hòa… nhanh nhẹn. | — | — |
| C07-S05 | 5:17–5:24 (7s) | Máy giữ trên MẶT Khuất Hoành, vô cảm; gãy ngón tay CHỈ bằng âm thanh. Nguồn: `assets/img/C07-S05.png`. *Ghi chú: Không được có hình bàn tay/ngón tay trong khung.* | Ken Burns: đẩy vào chậm | Hắn nâng bàn tay trái… Ba ngày. | — | Hai tiếng 'rắc' khô (SFX gỗ gãy), không rên la |
| C07-S06 | 5:24–5:35 (11s) | Mạc Tư quỳ, ôm tay trái giấu trong tay áo, nghiến răng ngẩng lên. Nguồn: `assets/img/C07-S06.png`. | Gần như tĩnh (zoom 1.03) | Mạc Tư nghiến răng… người nhà ta. | — | Thở nặng |
| C07-S07 | 5:35–5:43 (8s) | Khuất Hoành bật cười quay đi; thủy mặc mờ: nhiều tờ khế đã ký, chuông im. Nguồn: `assets/img/C07-S07.png`. | Ken Burns: lùi ra chậm | Khuất Hoành bật cười… — Tất nhiên. | — | Tiếng cười ngắn |

#### Cảnh 8 — Ký khế (5:43–7:19, 96 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C08-S01 | 5:43–5:50 (7s) | Lập Thệ Đường chật người; Khuất Hoành đứng, lưng quay về bức Lệ chung; dòng 17 mờ, cùng vị trí như C03 (GHÉP A01, làm mờ). Nguồn: `assets/img/C08-S01.png`. *Ghi chú: Ghép A01-wall vào tường, gblur ~6px để dòng 17 mờ; vị trí dòng 17 giữ như C03-S01.* | Ken Burns: đẩy vào chậm | Ngày ký… lưng quay về bức Lệ chung. | — | Đám đông rì rầm |
| C08-S02 | 5:50–5:57 (7s) | Cận tay Khuất Hoành đọc từng chữ, tự tay điền ranh đất (chữ trên giấy không đọc được). Nguồn: `assets/img/C08-S02.png`. | Gần như tĩnh (zoom 1.03) | Hắn không coi thường ai… ranh đất. | — | Bút lông |
| C08-S03 | 5:57–6:06 (9s) | Mạc Tư bên kia bàn, tay trái băng nẹp; mặc cả 30. Nguồn: `assets/img/C08-S03.png`. | Gần như tĩnh (zoom 1.03) | — Giá hai mươi… — Ba mươi… — Phải. | — | — |
| C08-S04 | 6:06–6:13 (7s) | Khuất Hoành cười, đặt hai ngón tay lên Chuông Thệ (A03). Nguồn: `assets/img/C08-S04.png`. | Ken Burns: đẩy vào chậm | Khuất Hoành cười… khác mẫu châu. | Góc màn hình: "Thề dối → chuông kêu ngay" (O13) | Kim loại chạm nhẹ |
| C08-S05 | 6:13–6:21 (8s) | Mạc Tư giơ tay phải thề; đám đông nín thở. Nguồn: `assets/img/C08-S05.png`. | Ken Burns: đẩy vào chậm | — Ta thề… không một chữ nào khác. Cả đường nín thở. | (O13 còn) | Nhạc rút gần hết |
| C08-S06 | 6:21–6:25 (4s) | Cận chuông, đứng im, bụi lơ lửng. Nguồn: Tài sản cố định `fixed/A03-bell`. | Đẩy vào điểm (0.5, 0.45), zoom 1.3→1.4 | Chuông im. | (O13 còn) | IM LẶNG 1 nhịp |
| C08-S07 | 6:25–6:29 (4s) | Khuất Hoành ngẩng nhìn lên tường, ngón tay vẫn trên chuông (góc thấp từ phía trước, tường ngoài khung). Nguồn: `assets/img/C08-S07.png`. | Lia lên chậm | Hắn liếc lên tường… — Bức Lệ chung kia, châu ban? | (O13 còn) | — |
| C08-S08 | 6:29–6:33 (4s) | POV: ấn châu đỏ ở góc TRÊN PHẢI bức Lệ chung, nét; dòng 17 nằm ngoài khung/mờ (R2-3). Nguồn: Tài sản cố định `fixed/A01-wall`. *Ghi chú: Crop từ A01-wall quanh ấn châu (x≈0.73, y≈0.15), zoom 2.2: dòng 17 (y≈0.57) nằm ngoài khung.* | Đẩy vào điểm (0.73, 0.15), zoom 2.2→2.35 | (tiếp câu hỏi) | (O13 còn) | — |
| C08-S09 | 6:33–6:39 (6s) | Mạc Tư đáp bình thản. Nguồn: `assets/img/C08-S09.png`. | Gần như tĩnh (zoom 1.03) | — Ta thề: châu ban, có ấn châu. Chuông im. | (O13 hết) | Im lặng |
| C08-S10 | 6:39–6:48 (9s) | Khuất Hoành trầm ngâm; bóng mờ bức tường phủ thành chồng lên (thủy mặc). Nguồn: `assets/img/C08-S10.png`. | Ken Burns: đẩy vào chậm | Hắn kiểm nguồn gốc… thêm ba chữ. | — | Nhạc căng lại |
| C08-S11 | 6:48–6:56 (8s) | Toàn cảnh hai bên lập thệ, cả đường nhìn. Nguồn: `assets/img/C08-S11.png`. | Ken Burns: lùi ra chậm | Hai bên lập thệ… thân quyến. | — | — |
| C08-S12 | 6:56–6:59 (3s) | Ấn tổ họ Mạc dưới đất khẽ rung. Nguồn: Tài sản cố định `fixed/A05a-seal-mac`. | Ken Burns: đẩy vào chậm | Ngoài đồng, ấn tổ khẽ rung… | — | Rền đất (SFX) |
| C08-S13 | 6:59–7:02 (3s) | …đổi sang huy hiệu họ Khuất (A05b). Nguồn: Tài sản cố định `fixed/A05b-seal-khuat`. | Ken Burns: lùi ra chậm; fx: in | …đổi sang huy hiệu họ Khuất. | — | Rền tắt |
| C08-S14 | 7:02–7:10 (8s) | Ra tới cửa, Mạc Tư quay lại (bóng ngược sáng). Nguồn: `assets/img/C08-S14.png`. | Ken Burns: đẩy vào chậm | Ra tới cửa… có cao không? | — | Ồn đám đông nhỏ dần |
| C08-S15 | 7:10–7:19 (9s) | Cận Khuất Hoành, nụ cười tắt, mắt lạnh. Nguồn: `assets/img/C08-S15.png`. | Ken Burns: đẩy vào chậm | Nụ cười… Luật đứng về phía hắn. | — | Nhạc trầm xuống |

#### Cảnh 9 — Hai bên chuẩn bị (7:19–7:50, 31 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C09-S01 | 7:19–7:27 (8s) | Túi linh thạch đổi lấy lá Đồng Thuẫn phù (A04) qua quầy. Nguồn: `assets/img/C09-S01.png`. | Ken Burns: đẩy vào chậm | Chiều đó… Đồng Thuẫn phù. | — | Đá chạm quầy |
| C09-S02 | 7:27–7:34 (7s) | Hai bóng người (mẹ, em) đi trong đêm, nhìn từ phía sau, đèn lồng. Nguồn: `assets/img/C09-S02.png`. | Lia trái chậm; fx: night | Mẹ và em gái… đầu trấn. | — | Bước chân, gió |
| C09-S03 | 7:34–7:42 (8s) | Quán trọ: Phùng Cửu cúi đầu. Nguồn: `assets/img/C09-S03.png`. | Gần như tĩnh (zoom 1.03) | Ở quán trọ… Việc riêng. | — | Đèn dầu, im |
| C09-S04 | 7:42–7:50 (8s) | Khuất Hoành đọc sách, không ngẩng lên. Nguồn: `assets/img/C09-S04.png`. | Ken Burns: đẩy vào chậm | — Đi đi… thế là sạch. | — | Lật trang |

#### Cảnh 10 — Đêm thứ ba (7:50–9:05, 75 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C10-S01 | 7:50–7:57 (7s) | Đêm trăng, sân nhỏ; Mạc Tư ngồi một mình bên bàn khế đã vá, đèn dầu. Nguồn: `assets/img/C10-S01.png`. | Ken Burns: đẩy vào chậm | Đêm thứ ba… bàn khế đã vá. | — | Côn trùng đêm, nhạc căng |
| C10-S02 | 7:57–8:02 (5s) | Phùng Cửu bước qua cổng, kiếm bên hông. Nguồn: `assets/img/C10-S02.png`. | Ken Burns: đẩy vào chậm | Phùng Cửu bước qua cổng. | — | Cổng kẽo kẹt |
| C10-S03 | 8:02–8:08 (6s) | Khuất Hoành khoanh tay trên mái nhà đối diện, in bóng trăng. Nguồn: `assets/img/C10-S03.png`. | Lia lên chậm | Bên kia đường… khoanh tay đứng. | — | Gió trên mái |
| C10-S04 | 8:08–8:10 (2s) | Chèn 2 giây: cây cầu (tái dùng C04-S03, xử lý flashback). Nguồn: Tái dùng `img/C04-S03`. | Lia trái chậm; fx: fb | Như trên cây cầu năm ngoái. | — | Nước chảy vọng |
| C10-S05 | 8:10–8:16 (6s) | Cận Khuất Hoành từ dưới lên, mắt dõi xuống sân. Nguồn: `assets/img/C10-S05.png`. | Ken Burns: đẩy vào chậm | Người cẩn thận… tận mắt thấy. | — | — |
| C10-S06 | 8:16–8:23 (7s) | Mạc Tư đứng dậy nói to về phía phố. Nguồn: `assets/img/C10-S06.png`. | Ken Burns: đẩy vào chậm | Mạc Tư nói to… cho cả ngươi. | — | Tiếng vang trên phố |
| C10-S07 | 8:23–8:29 (6s) | Khuất Hoành mỉm cười. Nguồn: `assets/img/C10-S07.png`. | Gần như tĩnh (zoom 1.03) | — Ta có sai hắn đâu. Ta chỉ đứng xem. | — | Nhạc dâng |
| C10-S08 | 8:29–8:34 (5s) | [CLIP tùy chọn] Kiếm rời vỏ, ánh trăng chạy dọc lưỡi. Nguồn: Clip `assets/clips/C10-S08.mp4` hoặc ảnh `assets/img/C10-S08.png`. | Clip AI 5s (dự phòng: Ken Burns: đẩy vào chậm) | Kiếm rời vỏ. | — | SFX rút kiếm |
| C10-S09 | 8:34–8:42 (8s) | [CLIP tùy chọn] Vòm sáng đồng bùng quanh Mạc Tư, đỡ một kiếm rồi vỡ vụn như đồng xu (không máu). Nguồn: Clip `assets/clips/C10-S09.mp4` hoặc ảnh `assets/img/C10-S09.png`. | Clip AI 5s (dự phòng: Ken Burns: lùi ra chậm) | Ánh đồng bùng lên… thế đã là hại. | — | SFX vỡ kim loại/sứ; nhạc cắt |
| C10-S10 | 8:42–8:47 (5s) | Lập Thệ Đường tối, Chuông Thệ tự rung, vòng sóng sáng. Nguồn: `assets/img/C10-S10.png`. | Ken Burns: đẩy vào chậm; fx: night | Cùng lúc ấy… Chuông Thệ kêu. | — | CHUÔNG THỆ (SFX dài), nhạc im |
| C10-S11 | 8:47–8:54 (7s) | [CLIP tùy chọn] Khuất Hoành ôm ngực trên mái; vệt sáng rạn trên da như sứ nứt (KHÔNG máu). Nguồn: Clip `assets/clips/C10-S11.mp4` hoặc ảnh `assets/img/C10-S11.png`. | Clip AI 5s (dự phòng: Ken Burns: đẩy vào chậm) | Trên mái nhà… vỡ từng khúc. | — | SFX sứ rạn; nhạc trở lại |
| C10-S12 | 8:54–8:58 (4s) | Khuất Hoành trượt khỏi mái, rơi xuống đường (toàn cảnh, bóng). Nguồn: `assets/img/C10-S12.png`. | Lia xuống chậm | Hắn trượt khỏi mái… | — | Ngói rơi, thịch |
| C10-S13 | 8:58–9:05 (7s) | Phùng Cửu bỏ kiếm, áp tay vào lưng chủ, dồn linh lực. Nguồn: `assets/img/C10-S13.png`. | Ken Burns: đẩy vào chậm | Phùng Cửu bỏ kiếm… một lựa chọn. | — | Năng lượng ù ù |

#### Cảnh 11 — Ba chữ (phần A) (9:05–9:25, 20 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C11-S01 | 9:05–9:09 (4s) | Đường chủ Úc đáp xuống mặt đường, áo dừng bay, hào quang xanh thẫm. Nguồn: `assets/img/C11-S01.png`. | Lia xuống chậm | Đường chủ Úc tới… | — | Chuông còn ngân; gió hạ xuống |
| C11-S02 | 9:09–9:14 (5s) | Khuất Hoành nằm trên đường, vệt rạn sáng trên da, thở hắt (không máu); bóng lão Úc đổ lên. Nguồn: `assets/img/C11-S02.png`. | Ken Burns: đẩy vào chậm | Khuất Hoành thở ra từng chữ… | — | Thở gấp |
| C11-S03 | 9:14–9:17 (3s) | Cận lão Úc, nghiêm. Nguồn: `assets/img/C11-S03.png`. | Gần như tĩnh (zoom 1.03) | — Dòng mười bảy… Bản của trấn Hạ Tân. | — | — |
| C11-S04 | 9:17–9:21 (4s) | Cắt về Lập Thệ Đường: bức Lệ chung (A01), dòng 17 SÁNG LÊN và lần đầu đọc rõ (overlay cảnh C11-S04). Nguồn: Tài sản cố định `fixed/A01-wall`. *Ghi chú: assets/overlays/C11-S04.png 3840x2160: phủ dòng 17 bằng chữ thật + vầng sáng.* | Đẩy vào điểm (0.5, 0.567), zoom 1.0→1.25; fx: night | Hại: gồm tự tay, sai khiến, ngầm cho phép. | Overlay cảnh: dòng 17 đầy đủ, ba chữ cuối đỏ son | Ngân cao |
| C11-S05 | 9:21–9:25 (4s) | Cận ba chữ cuối dòng 17; NGẦM / CHO / PHÉP hiện từng chữ (lớp chữ dựng). Nguồn: Tài sản cố định `fixed/A01-wall`. *Ghi chú: assets/overlays/C11-S05.png = cùng file chữ với C11-S04 (copy).* | Đẩy vào điểm (0.70, 0.567), zoom 2.4→2.6; fx: night | Ba chữ. Ngầm. Cho. Phép. | NGẦM (O14) / CHO (O15) / PHÉP (O16) | 3 nhịp trống trầm theo từng chữ |

#### Cảnh 11 — Flashback 1 (9:25–9:28, 3 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C11-S06 | 9:25–9:28 (3s) | FLASHBACK 1: lão Hứa cắn hạt dưa, con dê (tái dùng C03-S05). Nguồn: Tái dùng `img/C03-S05`. | Lia phải chậm; fx: fb | (vọng) đứng nhìn mà không đuổi, cũng là hại | — | Whoosh flashback + tiếng vọng |

#### Cảnh 11 — phần B (9:28–9:41, 13 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C11-S07 | 9:28–9:41 (13s) | Thủy mặc chia đôi: cây cầu phủ thành | mái nhà Hạ Tân, cùng một bóng áo trắng. Nguồn: `assets/img/C11-S07.png`. | Lia phải chậm | Ở phủ thành… là hại. | — | Nhạc reveal dâng |

#### Cảnh 11 — Flashback 2 + 3 (9:41–9:46, 5 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C11-S08 | 9:41–9:43 (2s) | FLASHBACK 2: ngòi bút dừng trên dòng 17 bản phủ thành (tái dùng C04-S05). Nguồn: Tái dùng `img/C04-S05`. | Gần như tĩnh (zoom 1.03); fx: fb | — | — | Whoosh |
| C11-S09 | 9:43–9:46 (3s) | FLASHBACK 3: hai ngón tay trên chuông (tái dùng C08-S04). Nguồn: Tái dùng `img/C08-S04`. | Ken Burns: đẩy vào chậm; fx: fb | (vọng) — Ta thề: châu ban, có ấn châu. | — | Tiếng vọng; chuông im |

#### Cảnh 11 — phần C (9:46–10:14, 28 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C11-S10 | 9:46–9:59 (13s) | Bàn khế trống, bức Lệ chung và chuông, nhìn từ cửa (GHÉP A01). Nguồn: `assets/img/C11-S10.png`. | Ken Burns: lùi ra chậm | Ấn tổ bắt hắn ký ở đây… điều hắn vẫn làm. | — | Nhạc reveal |
| C11-S11 | 9:59–10:07 (8s) | Khuất Hoành nằm, vệt sáng trên da tắt thành xám (tu vi tan). Nguồn: `assets/img/C11-S11.png`. | Ken Burns: đẩy vào chậm | Mạch đạo vỡ nát… không dựng lại được. | — | Âm rút cạn |
| C11-S12 | 10:07–10:11 (4s) | Phùng Cửu bị hai nha dịch trấn giải đi, nhìn từ phía sau. Nguồn: `assets/img/C11-S12.png`. | Lia trái chậm | Phùng Cửu bị nha dịch… | — | Xích sắt |
| C11-S13 | 10:11–10:14 (3s) | Chuông Thệ dưới trăng, tĩnh. Nguồn: `assets/img/C11-S13.png`. | Ken Burns: lùi ra chậm; fx: out | Đêm ấy, Chuông Thệ chỉ kêu cho một người. | — | Dư âm chuông |

#### Cảnh 12 — Cái giá (10:14–11:25, 71 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| C12-S01 | 10:14–10:21 (7s) | Đám đông cầm đuốc đầy phố (mặt trong bóng). Nguồn: `assets/img/C12-S01.png`. | Lia phải chậm; fx: in | Người kéo đến đầy phố… | — | Đám đông rì rầm, lửa đuốc |
| C12-S02 | 10:21–10:26 (5s) | Tống Cương chen lên đầu, tay nắm hòn đá. Nguồn: `assets/img/C12-S02.png`. | Ken Burns: đẩy vào chậm | Tống Cương chen lên đầu… | — | — |
| C12-S03 | 10:26–10:30 (4s) | Hòn đá bay; Mạc Tư bước lên chắn trước Khuất Hoành đang nằm. Nguồn: `assets/img/C12-S03.png`. | Lia phải chậm | Hòn đá bay ra… bước lên một bước. | — | Whoosh đá |
| C12-S04 | 10:30–10:35 (5s) | Mạc Tư đứng chắn, trán rớm đỏ RẤT NHẸ. Nguồn: `assets/img/C12-S04.png`. | Gần như tĩnh (zoom 1.03) | Đá đập vào trán hắn. — Sao anh lại… | — | Thịch nhẹ; đám đông lặng |
| C12-S05 | 10:35–10:44 (9s) | Mạc Tư bình thản nói; đám đông sững sờ. Nguồn: `assets/img/C12-S05.png`. | Ken Burns: đẩy vào chậm | — Ta cũng đã thề… trói cả hai người. | — | Nhạc buồn vào |
| C12-S06 | 10:44–10:54 (10s) | Thủy mặc tượng trưng: sợi chỉ mực đỏ trói hai bóng người dưới bức tường. Nguồn: `assets/img/C12-S06.png`. | Ken Burns: lùi ra chậm | Thấy người khác hại… phải đứng chắn. | — | Nhạc buồn |
| C12-S07 | 10:54–11:04 (10s) | Rạng sáng, bờ ruộng tổ: Mạc Tư và Mạc Hòa nhìn từ phía sau (em nắm tay áo anh). Nguồn: `assets/img/C12-S07.png`. | Lia phải chậm | Sáng hôm sau… chữ ký của chính hắn. | — | Gió sớm, chim |
| C12-S08 | 11:04–11:09 (5s) | Ấn tổ dưới đất mang huy hiệu họ Khuất (A05b). Nguồn: Tài sản cố định `fixed/A05b-seal-khuat`. | Ken Burns: đẩy vào chậm | (tiếp) …huy hiệu họ Khuất… vĩnh viễn. | — | Rền nhẹ |
| C12-S09 | 11:09–11:15 (6s) | Cận mắt suối linh, bóng Mạc Tư nghiêng nhìn lần cuối. Nguồn: `assets/img/C12-S09.png`. | Ken Burns: đẩy vào chậm | — Anh thắng rồi à? … — Anh trả đủ rồi. | — | Nước suối |
| C12-S10 | 11:15–11:25 (10s) | Mạc Tư mài mực ở bàn góc trái, bức Lệ chung sau lưng (GHÉP A01, mờ), máy lùi dần. Nguồn: `assets/img/C12-S10.png`. | Ken Burns: lùi ra chậm; fx: out | Hắn quay về… Không ai đọc. | — | Nhạc kết, tắt dần |

#### Kết — màn hình CTA (11:25–11:30, 5 giây)

| Shot | Thời gian | Hình ảnh | Máy quay | Voiceover | Chữ trên màn hình | Âm thanh |
|---|---|---|---|---|---|---|
| END-S01 | 11:25–11:30 (5s) | Màn hình đen: câu hỏi CTA + dòng nhỏ "Hình ảnh và giọng đọc tạo bằng AI". Nguồn: Màn đen. | Gần như tĩnh (zoom 1.03) | — | CTA (O17) | Im lặng / dư âm |

---

## 6b. Prompt từng shot (dạng token)

Ghép: `{S}` (hoặc `{SC}`) + nội dung bên dưới + `, no text, no letters, 16:9`; negative chung ở mục 4.4. Bản đã ghép sẵn để copy–paste (kèm bản Midjourney và prompt chuyển động cho 4 clip) nằm trong **`prompts/prompts-full.md`**. Mọi ảnh lưu thành `assets/img/<SHOT>.png`, dự kiến 2–3 lượt tạo mỗi shot (mỗi lượt 4 biến thể trên Midjourney); shot có nhân vật đính kèm sheet tham chiếu.

**Cảnh 1 — Hook**

- `C01-S01` → không tạo mới (Tài sản cố định `fixed/A01-wall`)
- `C01-S02` → `assets/img/C01-S02.png`: `{S}, symbolic still life: a drawn sword blade and a small dark poison vial dissolving into swirling black ink clouds on rice paper, top-down view, dramatic candle light from the side, minimal composition`
- `C01-S03` → `assets/img/C01-S03.png`: `{S}, a tall man in a pristine layered white robe with silver cloud embroidery seen from behind, bending over a low wooden desk to sign a document, his face hidden, inside {HALL}, {WALL} rising above him in the background, warm candlelight, deep shadows, low-angle wide shot`
- `C01-S04` → `assets/img/C01-S04.png`: `{S}, extreme close-up of a hand in a white silk sleeve holding a slender writing brush, signing a contract paper, the writing completely hidden by the sleeve, a drop of black ink on the brush tip, warm candlelight, shallow depth of field`

**Cảnh 2 — Lời đề nghị và luật ấn tổ**

- `C02-S01` → `assets/img/C02-S01.png`: `{S}, establishing wide shot of {TOWN}, bright midday, soft haze, birds in the distance, calm atmosphere`
- `C02-S02` → `assets/img/C02-S02.png`: `{S}, wide interior shot of {HALL} at noon, sunlight shafts through the doorway, {MT} sitting at the scribe desk in the front-left corner writing with a brush, {WALL} out of focus in the background, a few townspeople at other desks`
- `C02-S03` → `assets/img/C02-S03.png`: `{S}, medium shot, {PC} sitting down heavily across a low writing desk, looming and imposing, cold confident look, seen from the scribe's side of the desk, noon light, oath hall interior softly blurred`
- `C02-S04` → `assets/img/C02-S04.png`: `{S}, over-the-shoulder shot from behind a stocky steward in a charcoal-brown robe, his hand pushing a small cloth pouch of glowing pale-blue spirit stones across a wooden desk toward a young scribe in an indigo-grey robe, noon light`
- `C02-S05` → `assets/img/C02-S05.png`: `{S}, wide landscape of {FIELD}, early morning mist, ink-wash hills behind, serene and precious`
- `C02-S06` → không tạo mới (Tài sản cố định `fixed/A05a-seal-mac`)
- `C02-S07` → `assets/img/C02-S07.png`: `{S}, the same small terraced field turned into a barren cracked dry plot, withered stalks, the spring pool dried into dust, desaturated grey palette, overcast light, desolate, wide shot`
- `C02-S08` → `assets/img/C02-S08.png`: `{S}, close-up portrait of {MT}, calm unreadable expression, looking straight across the desk, soft noon side light, background blurred oath hall`
- `C02-S09` → `assets/img/C02-S09.png`: `{S}, low-angle medium shot, {PC} standing up from the desk, glancing up with contempt toward an old framed paper notice high on the wall which is out of focus at the top edge of the frame, noon light, oath hall interior`

**Cảnh 3 — Bức tường, con dê và Chuông Thệ**

- `C03-S01` → `assets/img/C03-S01.png`: `{S}, wide shot from behind, the back of {MT} standing in the left foreground looking up at {WALL} on the plaster back wall of an old oath hall, straight-on composition, noon light shafts, dust motes`
- `C03-S02` → `assets/img/C03-S02.png`: `{S}, medium-wide shot from inside the hall, {MH} stepping through the bright doorway carrying a small bamboo lunch basket, curious relaxed posture, seen from the side at a distance, warm noon backlight`
- `C03-S03` → `assets/img/C03-S03.png`: `{S}, wide shot from behind, a young scribe in an indigo-grey robe and a small girl with braided hair loops standing side by side at a distance, looking up at a large framed paper notice on the wall which is softly out of focus, quiet noon light, peaceful`
- `C03-S04` → `assets/img/C03-S04.png`: `{SC}, {HU} raising one hand solemnly to swear an oath beside a low bamboo fence, a blooming peach orchard behind the fence, a neighbor watching suspiciously, 40 years ago village scene`
- `C03-S05` → `assets/img/C03-S05.png`: `{SC}, {HU} sitting on a small stool happily cracking sunflower seeds, watching his mischievous white goat eat a peach orchard completely bare, leaves flying, comedic contrast`
- `C03-S06` → `assets/img/C03-S06.png`: `{SC}, a crowd of villagers laughing and pointing, in the front an official messenger in a dark-blue robe adding three small ink strokes with a brush to a large framed paper notice on a wall, cheerful festive mood`
- `C03-S07` → không tạo mới (Tài sản cố định `fixed/A03-bell`)
- `C03-S08` → `assets/img/C03-S08.png`: `{S}, symbolic ink-wash image: a bronze bell ringing, its sound drawn as expanding concentric ink rings across the sky above small town rooftops, far away a silhouette of an old official in a long robe flying in on the wind, dusk light`
- `C03-S09` → `assets/img/C03-S09.png`: `{S}, symbolic diagram-like ink-wash illustration: two dark human silhouettes side by side, the larger one has glowing meridian lines inside its body cracking like porcelain, faint red mist around the smaller one, abstract, no blood, dark paper background`

**Cảnh 4 — Tờ khế của lão Tống, lá phù màu đồng**

- `C04-S01` → `assets/img/C04-S01.png`: `{S}, medium shot, {TC} placing a folded paper contract copy on a scribe's low wooden desk with a trembling hand, late afternoon amber light, oath hall interior blurred`
- `C04-S02` → `assets/img/C04-S02.png`: `{S}, close-up of {TC}, speaking with restrained grief and anger, tears held back, late afternoon light, shallow depth of field`
- `C04-S03` → `assets/img/C04-S03.png`: `{S}, distant wide shot, a tall figure in a white robe standing still on an arched stone bridge looking down at a dark river at dusk, only ripples on the water, nobody in the water, cold blue mist, lonely and ominous, desaturated memory tone`
- `C04-S04` → `assets/img/C04-S04.png`: `{S}, top-down close-up of an old paper document copy lying on a wooden desk beside an ink stone, the page shows rows of faint blank ruled lines with no writing, one hand in an indigo-grey sleeve holding it flat, afternoon light`
- `C04-S05` → `assets/img/C04-S05.png`: `{S}, macro close-up of a brush tip frozen in mid-air above a paper page, a drop of black ink about to fall, ink-stained fingertips, tense stillness, shallow depth of field`
- `C04-S06` → `assets/img/C04-S06.png`: `{S}, night market stall lit by amber paper lanterns, rows of talismans on a wooden rack, {MT} standing still for a long time in front of {TAL} displayed on a small stand, medium-wide shot from the side, warm lantern light against blue night`

**Cảnh 5 — Dồn ép 1: mất vụ, mất kế sinh nhai**

- `C05-S01` → `assets/img/C05-S01.png`: `{S}, distant wide shot at night, a small terraced rice field burning, orange flames and drifting embers against dark ink-wash hills, no people visible, smoke under moonlight`
- `C05-S02` → `assets/img/C05-S02.png`: `{S}, low angle close shot, an overturned low wooden writing desk on a packed-earth floor, black ink spreading across scattered papers, a stocky man's boots and his hand in a leather bracer brushing dust off, morning light`
- `C05-S03` → `assets/img/C05-S03.png`: `{S}, wide shot of an oath hall, an empty spot in front of a righted battered desk in the front-left corner, {MT} sitting alone, townspeople keeping their distance and avoiding his eyes, cold morning light`
- `C05-S04` → `assets/img/C05-S04.png`: `{S}, {UC} sitting at a raised dark wooden desk reading a thick ledger without looking up, {MT} standing small in front of the desk, composition emphasizing distance and indifference, dim interior light`

**Cảnh 6 — Dồn ép 2: thuốc của mẹ**

- `C06-S01` → `assets/img/C06-S01.png`: `{S}, interior of a small town apothecary with walls of wooden herb drawers and a plain blank wooden signboard, a nervous young shop clerk glancing toward the doorway, outside the doorway a dark silhouette of a man standing guard, the clerk shaking his head, afternoon light`
- `C06-S02` → `assets/img/C06-S02.png`: `{S}, dark small bedroom lit by a single tiny oil lamp, {ME} lying on a simple bed, focus on her hand tightly clutching a folded cloth handkerchief, in the background a small girl sitting with her back to the camera, no blood visible, somber`
- `C06-S03` → `assets/img/C06-S03.png`: `{S}, night street at the edge of a small town, a wooden gate, two dark silhouettes of guards standing under a single hanging lantern, long shadows, cold moonlight, oppressive mood`
- `C06-S04` → `assets/img/C06-S04.png`: `{S}, close-up of a scribe's ink-stained fingers tapping on a worn wooden desk at dawn, an oil lamp almost burned out, pale blue dawn light through a window, quiet tension`

**Cảnh 7 — Dồn ép 3: Khuất Hoành tự đến**

- `C07-S01` → `assets/img/C07-S01.png`: `{S}, low-angle shot, {KH} stepping through a simple wooden courtyard gate, overcast grey-white daylight, his white robe the brightest thing in frame, calm and terrifying`
- `C07-S02` — CLIP ứng viên → `assets/img/C07-S02.png`: `{S}, dynamic shot of a small packed-earth courtyard, a circular shockwave of invisible pressure blasting dust and dry leaves outward, {MT} forced down onto one knee, his knee hitting the ground, robe hems whipping, overcast light`
- `C07-S03` → `assets/img/C07-S03.png`: `{S}, medium shot, {KH} looking down calmly at someone kneeling out of frame, faint polite smile, hands relaxed behind his back, overcast light, courtyard background`
- `C07-S04` → `assets/img/C07-S04.png`: `{S}, wide shot of a poor courtyard, {KH} in the foreground turning his head toward a kitchen doorway far in the background, where a tiny figure of a girl is half hidden behind the door frame, her face not visible, large empty distance between them, overcast light`
- `C07-S05` → `assets/img/C07-S05.png`: `{S}, tight close-up of {KH}'s face only, emotionless half-lidded eyes looking down, nothing else visible, overcast light, cold stillness`
- `C07-S06` → `assets/img/C07-S06.png`: `{S}, medium shot, {MT} kneeling on the dirt, holding his left hand against his chest hidden inside his sleeve, gritting his teeth, looking up with cold determination, sweat on his brow, overcast light, no blood`
- `C07-S07` → `assets/img/C07-S07.png`: `{S}, {KH} laughing lightly and turning away, behind him a faint ghostly ink-wash montage of many stacked signed contracts and a silent bronze bell, double exposure effect, overcast light`

**Cảnh 8 — Ký khế**

- `C08-S01` → `assets/img/C08-S01.png`: `{S}, wide shot of {HALL} packed with townspeople, {KH} standing at the main oath desk with his back to {WALL}, the wall panel softly out of focus, dusty light shafts, tense atmosphere`
- `C08-S02` → `assets/img/C08-S02.png`: `{S}, close-up of elegant hands in white silk sleeves holding a writing brush over a contract paper, carefully filling in a field, the writing blurred and unreadable, jade pendant visible, warm interior light`
- `C08-S03` → `assets/img/C08-S03.png`: `{S}, medium shot across the oath desk, {MT} with {MT_HAND} resting on the desk, steady gaze, crowded hall softly blurred behind him, interior light`
- `C08-S04` → `assets/img/C08-S04.png`: `{S}, medium close-up, {KH} smiling and placing two fingers lightly on {BELL} which hangs beside the oath desk, crowded hall blurred behind, interior light`
- `C08-S05` → `assets/img/C08-S05.png`: `{S}, medium shot, {MT} raising his right hand to swear an oath, {MT_HAND} lowered at his side, townspeople behind holding their breath, still dusty air, interior light`
- `C08-S06` → không tạo mới (Tài sản cố định `fixed/A03-bell`)
- `C08-S07` → `assets/img/C08-S07.png`: `{S}, low-angle medium shot from the front, {KH} lifting his gaze upward to something high behind and above the camera, two fingers still resting on a bronze bell, interior light`
- `C08-S08` → không tạo mới (Tài sản cố định `fixed/A01-wall`)
- `C08-S09` → `assets/img/C08-S09.png`: `{S}, close-up of {MT} answering calmly, eyes steady, faint dust in the air, interior light, shallow depth of field`
- `C08-S10` → `assets/img/C08-S10.png`: `{S}, close-up of {KH} thinking with a satisfied look, a faint ghostly double exposure of a grand city hall with an official notice panel behind him, ink-wash memory effect, interior light`
- `C08-S11` → `assets/img/C08-S11.png`: `{S}, wide symmetrical shot of the oath desk, {KH} and {MT} standing on opposite sides each raising a right hand to swear, {MT_HAND}, townspeople crowding around, the bronze bell between them, solemn light`
- `C08-S12` → không tạo mới (Tài sản cố định `fixed/A05a-seal-mac`)
- `C08-S13` → không tạo mới (Tài sản cố định `fixed/A05b-seal-khuat`)
- `C08-S14` → `assets/img/C08-S14.png`: `{S}, {MT} standing in a bright doorway turning back over his shoulder, backlit silhouette with rim light, {MT_HAND}, interior of the hall dark in the foreground`
- `C08-S15` → `assets/img/C08-S15.png`: `{S}, extreme close-up of {KH}, his polite smile fading into cold narrowed eyes, faint silver aura, dim interior light, menacing calm`

**Cảnh 9 — Hai bên chuẩn bị**

- `C09-S01` → `assets/img/C09-S01.png`: `{S}, close-up over a wooden stall counter, a hand with a bandaged left hand nearby pushing a small pouch of pale-blue spirit stones, the seller's hand passing {TAL}, dusk amber light`
- `C09-S02` → `assets/img/C09-S02.png`: `{S}, night lane in a small town, seen from behind: a frail woman in a faded shawl and a small girl walking away hand in hand carrying a paper lantern, long shadows, moonlight, quiet sadness`
- `C09-S03` → `assets/img/C09-S03.png`: `{S}, inn room at night lit by an oil lamp, {PC} bowing his head respectfully toward someone seated, medium shot, warm lamp light and deep shadows`
- `C09-S04` → `assets/img/C09-S04.png`: `{S}, {KH} sitting by an oil lamp reading a thread-bound book, not looking up, calm indifferent face, inn room at night, warm lamp light`

**Cảnh 10 — Đêm thứ ba**

- `C10-S01` → `assets/img/C10-S01.png`: `{S}, night, full moon, {YARD}, {MT} sitting alone at the patched desk with {MT_HAND}, a single oil lamp glowing, moonlight blue and lamp amber contrast, wide shot`
- `C10-S02` → `assets/img/C10-S02.png`: `{S}, night, {PC} stepping through a wooden courtyard gate, hand resting on his sword hilt, moonlight on his shoulders, menacing silhouette`
- `C10-S03` → `assets/img/C10-S03.png`: `{S}, night, {KH} standing with arms crossed on the tiled rooftop of a two-storey house across the lane, silhouetted against a huge full moon, robe moving in the wind, watching`
- `C10-S04` → không tạo mới (Tái dùng `img/C04-S03`)
- `C10-S05` → `assets/img/C10-S05.png`: `{S}, night, low-angle close-up of {KH} on the rooftop looking down, moonlight on his face, cold watchful eyes`
- `C10-S06` → `assets/img/C10-S06.png`: `{S}, night, {MT} standing up beside the lamp-lit desk and calling out loudly toward the rooftop across the lane, {MT_HAND}, determined face, moonlight`
- `C10-S07` → `assets/img/C10-S07.png`: `{S}, night, medium close-up of {KH} on the rooftop smiling faintly, arms still crossed, moonlit`
- `C10-S08` — CLIP ứng viên → `assets/img/C10-S08.png`: `{S}, night, extreme close-up of a sword being drawn from a plain black scabbard, moonlight glint running along the blade, a stocky hand in a leather bracer`
- `C10-S09` — CLIP ứng viên → `assets/img/C10-S09.png`: `{S}, night, a dome of warm bronze light flaring around {MT} beside the lamp-lit desk, a sword strike hitting the dome, the dome shattering into glowing coin-like bronze fragments flying outward, he is unharmed, no blood, dramatic`
- `C10-S10` → `assets/img/C10-S10.png`: `{S}, night, the dark empty interior of an oath hall, {BELL} swinging by itself and ringing, concentric rings of pale light rippling outward from it, dust shaking loose, moonlight through the doorway`
- `C10-S11` — CLIP ứng viên → `assets/img/C10-S11.png`: `{S}, night, {KH} on the rooftop clutching his chest, {KH_CRACK}, his silver aura shattering, robe fluttering, moonlight, dramatic but not gory`
- `C10-S12` → `assets/img/C10-S12.png`: `{S}, night, wide shot, a figure in a white robe sliding off the edge of a tiled roof and falling toward the street, falling roof tiles, moonlit silhouette, no blood`
- `C10-S13` → `assets/img/C10-S13.png`: `{S}, night street, {PC} kneeling with his sword dropped on the ground beside him, pressing both palms on the back of a collapsed man in a white robe, channeling glowing qi, desperate loyalty, moonlight, no blood`

**Cảnh 11 — Ba chữ (phần A)**

- `C11-S01` → `assets/img/C11-S01.png`: `{S}, night street, {UC} landing lightly on the ground from the sky, robes settling, deep-blue aura, moonlight, low angle`
- `C11-S02` → `assets/img/C11-S02.png`: `{S}, night, top-down shot of {KH} lying on the street gasping, {KH_CRACK}, the long shadow of an old official falling over him, moonlight`
- `C11-S03` → `assets/img/C11-S03.png`: `{S}, night, close-up of {UC}, stern and impartial, moonlight, deep-blue aura`
- `C11-S04` → không tạo mới (Tài sản cố định `fixed/A01-wall`)
- `C11-S05` → không tạo mới (Tài sản cố định `fixed/A01-wall`)

**Cảnh 11 — Flashback 1**

- `C11-S06` → không tạo mới (Tái dùng `img/C03-S05`)

**Cảnh 11 — phần B**

- `C11-S07` → `assets/img/C11-S07.png`: `{S}, split composition ink-wash diptych: on the left a white-robed figure standing on a stone bridge over a dark river at dusk, on the right the same figure standing on a tiled rooftop under a full moon, mirrored poses, a vertical ink stroke dividing the two halves`

**Cảnh 11 — Flashback 2 + 3**

- `C11-S08` → không tạo mới (Tái dùng `img/C04-S05`)
- `C11-S09` → không tạo mới (Tái dùng `img/C08-S04`)

**Cảnh 11 — phần C**

- `C11-S10` → `assets/img/C11-S10.png`: `{S}, night, wide shot from the doorway of an empty oath hall, the main oath desk empty, a bronze bell on its stand still, {WALL} on the back wall faintly glowing, moonlight shafts, quiet aftermath`
- `C11-S11` → `assets/img/C11-S11.png`: `{S}, night, close shot of {KH} lying on the street, the glowing crack lines on his skin fading into dull grey, his silver aura gone, empty eyes, moonlight, no blood`
- `C11-S12` → `assets/img/C11-S12.png`: `{S}, night street, seen from behind, {PC} with hands bound being led away by two town constables in simple dark uniforms with lanterns, moonlight`
- `C11-S13` → `assets/img/C11-S13.png`: `{S}, night, {BELL} under the eave of an old oath hall, perfectly still, full moon behind the roof, quiet and final`

**Cảnh 12 — Cái giá**

- `C12-S01` → `assets/img/C12-S01.png`: `{S}, night street filled with an angry crowd of townspeople holding torches, faces mostly in shadow, orange torchlight against blue night, wide shot`
- `C12-S02` → `assets/img/C12-S02.png`: `{S}, night, {TC} pushing to the front of a torch-lit crowd, gripping a rough stone in his fist, grief and rage, torchlight`
- `C12-S03` → `assets/img/C12-S03.png`: `{S}, night, dynamic wide shot, a stone flying through torchlight, {MT} stepping forward to shield a fallen man in a white robe lying on the street behind him, {MT_HAND}`
- `C12-S04` → `assets/img/C12-S04.png`: `{S}, night, medium shot of {MT} standing firm between the crowd and the fallen man, a very small faint red mark on his forehead, no dripping blood, calm eyes, torchlight`
- `C12-S05` → `assets/img/C12-S05.png`: `{S}, night, {MT} speaking quietly to the stunned torch-lit crowd, a very small faint red mark on his forehead, {MT_HAND}, torches lowering`
- `C12-S06` → `assets/img/C12-S06.png`: `{S}, symbolic ink-wash image: two dark silhouettes of men standing apart beneath a huge framed paper notice panel, a thin seal-red ink thread binding their wrists together, abstract, empty rice paper space`
- `C12-S07` → `assets/img/C12-S07.png`: `{S}, dawn, seen from behind, {MT} and a small girl with braided hair loops holding his sleeve standing at the edge of {FIELD}, pale celadon dawn light, mist, quiet loss`
- `C12-S08` → không tạo mới (Tài sản cố định `fixed/A05b-seal-khuat`)
- `C12-S09` → `assets/img/C12-S09.png`: `{S}, dawn, close shot of a tiny spring pool glowing with soft jade light among rice stalks, the reflection of a young man's face looking down into it, gentle ripples`
- `C12-S10` → `assets/img/C12-S10.png`: `{S}, wide shot of {HALL} in soft morning light, {MT} sitting at the scribe desk in the front-left corner grinding ink on an ink stone, {MT_HAND}, {WALL} behind him out of focus, nobody looking at it, calm and melancholic`

**Kết — màn hình CTA**

- `END-S01` → không tạo mới (Màn đen)

---

## 7. Giọng đọc

### 7.1 Giọng
- **Nam, trầm, giọng Nam**, khoảng 25–40 tuổi. Lạnh, chắc, nhịp nhanh vừa, không than thở, không kịch hóa quá.
- **Một người kể cho cả bài** (theo brief). Lời thoại chỉ đổi sắc thái nhẹ, không giả giọng trẻ em hay giọng nữ:
  - Khuất Hoành: nhỏ, chậm, lịch sự lạnh.
  - Phùng Cửu: cộc, ngắn.
  - Lão Úc: khô, đều.
  - Mạc Hòa: nhẹ hơn, không giả giọng trẻ con.
- Tốc độ: bắt đầu ở mức mặc định (1.0). Mục tiêu 150–160 chữ/phút. Chỉnh trong khoảng 0,95–1,05; không vượt 1,1 vì sẽ mất độ rõ.

### 7.2 Xuất file
Mỗi đoạn một file, đặt trong `assets/vo/`. Cách chia này giúp chỉnh nhịp và thu lại từng đoạn mà không ảnh hưởng đoạn khác.

| File | Nội dung |
|---|---|
| `VO_C01` … `VO_C10` | Cảnh 1 đến 10 |
| `VO_C11A` | Từ "Đường chủ Úc tới…" đến "…Ngầm. Cho. Phép." |
| `VO_C11B` | "Ở phủ thành… là hại." |
| `VO_C11C` | Từ "Ấn tổ bắt hắn ký ở đây…" đến "…chỉ kêu cho một người." |
| `VO_C12` | Cảnh 12 |
| `VO_FB1`, `VO_FB3` (tùy chọn) | Hai câu vọng trong flashback. Đọc khẽ hơn; `build.sh` tự thêm tiếng vọng |

Đuôi `.wav`, `.mp3` hay `.m4a` đều được. Cắt bỏ khoảng lặng thừa ở đầu và cuối mỗi file, chỉ giữ tối đa 0,2 giây; khoảng nghỉ giữa các đoạn do `edit/segments.tsv` thêm vào.

### 7.3 Lời đọc

Ký hiệu ngắt nghỉ: ` / ` = nghỉ ngắn (~0,3 giây), ` // ` = nghỉ dài (~0,8 giây), ` /// ` = nghỉ rất dài (~1,2 giây). Trước khi dán vào công cụ TTS, đổi ký hiệu sang cú pháp của công cụ đó. Ví dụ: xuống dòng hoặc thêm dấu chấm; thẻ `<break time="0.8s"/>` nếu công cụ hỗ trợ `[CẦN XÁC MINH cú pháp ngắt của Vbee/ElevenLabs]`. Dấu gạch ngang "—" đầu lời thoại không đọc ra.

Lưu ý phát âm (nghe lại sau khi thu): Mạc Tư, Khuất Hoành, Phùng Cửu, Úc, Tống Cương; Lập Thệ Đường, Lệ chung, Chuông Thệ, ấn tổ, ấn châu; Dẫn Khí, Trúc Mạch, Ngưng Đan; linh mễ, linh thạch, Đồng Thuẫn phù; phủ Tùng Lĩnh, trấn Hạ Tân. Nếu TTS đọc sai, dùng từ điển phát âm của công cụ thay vì sửa chữ trong kịch bản. "Ta…" ở C11A là thở hắt, ngắt dài.

**`VO_C01` — Cảnh 1 — Hook** (ước tính 22s; 57 chữ)

```text
Có người báo thù bằng kiếm. / Có người báo thù bằng độc. //
Mạc Tư báo thù bằng ba chữ, / nằm ở dòng thứ mười bảy của một bức Lệ chung. //
Ba chữ ấy đã nằm đó bốn mươi năm. //
Hắn không cần viết thêm chữ nào. / Kẻ thù của hắn tự đứng dưới đó mà ký tên.
```

**`VO_C02` — Cảnh 2 — Lời đề nghị và luật ấn tổ** (ước tính 73s; 185 chữ)

```text
Trấn Hạ Tân, / Lập Thệ Đường. // Mạc Tư, hai mươi bốn tuổi, Dẫn Khí tầng sáu, ngồi bàn khế góc trái, viết thuê ba đồng một tờ.
Trưa nay, người ngồi trước bàn hắn là Phùng Cửu, / quản sự Khuất gia ở phủ Tùng Lĩnh, / Trúc Mạch sơ kỳ.
— Thiếu chủ nhà ta mua ruộng tổ họ Mạc. / Hai mươi linh thạch.
Một phần mười giá chợ. // Khuất thiếu chủ kẹt ở Trúc Mạch đỉnh ba năm, cần mắt suối linh trong ruộng ấy để phá Ngưng Đan.
Sao không cướp? // Vì ruộng tổ mang ấn tổ. / Ấn tổ chỉ đổi chủ theo một cách: / chủ cũ tự miệng lập thệ nhượng đất, / tại Lập Thệ Đường nơi đất nằm. // Chủ cũ chết trước khi nhượng, / đất chết theo. / Cướp hay giết, / chỉ được một bãi đất khô.
Ấn tổ không hỏi vì sao người ta ký. / Nó chỉ hỏi ai ký.
— Không bán.
Phùng Cửu đứng dậy, liếc lên bức tường cũ:
— Khuất gia xưa nay chỉ ký khế ở phủ thành. / Lần này phải hạ cố tới đây, / ngươi nên thấy vinh hạnh.
```

**`VO_C03` — Cảnh 3 — Bức tường, con dê và Chuông Thệ** (ước tính 81s; 206 chữ)

```text
Mạc Hòa, em gái hắn, mười một tuổi, mang cơm tới, thấy anh đang nhìn bức tường:
— Tờ giấy cũ ấy là gì?
— Lệ chung. / Châu ban, trấn nào cũng treo một bản. / Ký khế ở đây là ký luôn cả bức tường. // Lời thề trói người theo chữ, / không theo ý.
Hắn kể chuyện lão Hứa. / Bốn mươi năm trước, lão thề không hại vườn đào nhà bên. / Lão không đụng một cành. / Lão chỉ ngồi cắn hạt dưa, nhìn con dê nhà mình ăn trụi cả vườn. // Chuông không kêu, / vì Lệ chung khi ấy chỉ ghi: / hại là tự tay, hoặc sai khiến. // Cả trấn cười ba tháng. / Rồi châu cho trấn thêm ba chữ vào bản của riêng mình. // Từ đó, ở Hạ Tân, / đứng nhìn mà không đuổi, / cũng là hại.
Mạc Hòa chỉ quả chuông đồng phủ bụi dưới mái.
— Chuông Thệ. / Thề dối, nó kêu ngay. // Phạm thề, tức là lúc việc hại xảy ra, / nó kêu, / và đường chủ Úc, một lão Ngưng Đan, tới trước khi tiếng chuông tắt. // Người phạm thề bị tâm ma phản phệ. / Dẫn Khí thì thổ huyết. / Từ Trúc Mạch trở lên, mạch đạo nứt. // Cảnh giới càng cao, / trả càng nặng.
```

**`VO_C04` — Cảnh 4 — Tờ khế của lão Tống, lá phù màu đồng** (ước tính 51s; 127 chữ)

```text
Chiều, Tống Cương, con trai lão Tống ở phủ thành, đặt lên bàn hắn bản sao một tờ khế.
— Năm ngoái cha tôi bán ruộng cho Khuất gia. / Khuất thiếu chủ thề không hại cha tôi. / Ba ngày sau, cha tôi chết đuối. // Có người thấy hắn đứng trên cầu. / Chỉ đứng xem. / Chuông không kêu. // Khế này có kẽ hở nào không?
Mạc Tư lật sang bản Lệ chung phủ thành chép kèm. / Dòng mười bảy: / "Hại: gồm tự tay, sai khiến."
Ngòi bút hắn dừng lại một nhịp. //
— Không có kẽ hở. / Khế đúng luật phủ thành.
Tối đó, ở sạp bùa đầu chợ, hắn đứng rất lâu trước một lá Đồng Thuẫn phù. / Đỡ trọn một đòn Trúc Mạch. / Giá ba mươi linh thạch.
```

**`VO_C05` — Cảnh 5 — Dồn ép 1: mất vụ, mất kế sinh nhai** (ước tính 34s; 83 chữ)

```text
Hắn không bán. // Đêm thứ ba, vụ linh mễ sắp gặt cháy rụi. / Không ai thấy ai châm lửa. // Ấn tổ giữ đất, / không giữ lúa.
Sáng hôm sau, bàn khế của hắn bị lật. / Phùng Cửu phủi tay: "Trượt chân." // Không ai dám ngồi trước bàn họ Mạc nữa.
Hắn tìm đường chủ Úc. / Lão không ngẩng lên.
— Đường chỉ xét lời thề. / Ép mua ép bán không phải việc của đường. / Chưa ai thề gì, / ta không có gì để xét.
```

**`VO_C06` — Cảnh 6 — Dồn ép 2: thuốc của mẹ** (ước tính 28s; 69 chữ)

```text
Mẹ hắn ho đã hai năm. / Tiểu nhị dược đường liếc ra cửa, chỗ người của Phùng Cửu đứng, / rồi lắc đầu: / "Nhà họ Mạc, hết thuốc."
Đêm thứ tám, mẹ hắn ho ra máu. / Mạc Hòa cắn môi, không dám khóc thành tiếng. // Hai đầu trấn đều có người canh.
Mạc Tư thức đến sáng, / gõ ngón tay lên mặt bàn, / đếm. // Gõ đến ba mươi thì dừng.
```

**`VO_C07` — Cảnh 7 — Dồn ép 3: Khuất Hoành tự đến** (ước tính 54s; 141 chữ)

```text
Ngày thứ mười, Khuất Hoành tự đến. // Áo trắng, / giọng nhỏ, / chưa bao giờ phải nói to. // Uy áp Trúc Mạch đỉnh đè xuống. / Đầu gối Mạc Tư đập xuống nền đất.
— Ta không giết ngươi. / Ngươi chết thì đất chết. / Mẹ ngươi, ta cũng chẳng cần đụng tới.
Hắn liếc sang Mạc Hòa.
— Bếp phủ ta đang thiếu người. / Con bé này nhanh nhẹn.
Hắn nâng bàn tay trái của Mạc Tư lên. // Hai tiếng rắc khô. //
— Tay phải để ký. / Ba ngày.
Mạc Tư nghiến răng:
— Ta ký. / Nhưng ký theo mẫu châu. / Khế linh điền, mẫu châu bắt buộc thề hai chiều. / Ngươi cũng phải thề không hại ta và người nhà ta.
Khuất Hoành bật cười. / Mẫu châu, hắn đã ký hơn chục lần. / Lần nào cũng thề câu ấy. / Chưa lần nào chuông kêu.
— Tất nhiên.
```

**`VO_C08` — Cảnh 8 — Ký khế** (ước tính 96s; 243 chữ)

```text
Ngày ký, Lập Thệ Đường chật người. / Khuất Hoành đứng trước bàn khế, / lưng quay về bức Lệ chung.
Hắn không coi thường ai. / Hắn đọc từng chữ, / tự tay điền ranh đất.
— Giá hai mươi linh thạch.
— Ba mươi, / Mạc Tư nói.
— Mặc cả tiền mua quan tài à?
— Phải.
Khuất Hoành cười, gật đầu. / Rồi hắn đặt hai ngón tay lên Chuông Thệ.
— Thề đi. / Ngoài tên, ranh đất và giá, / tờ khế này không có chữ nào khác mẫu châu.
— Ta thề. / Ngoài tên, ranh đất và giá, / không một chữ nào khác.
Cả đường nín thở. // Chuông im.
Hắn liếc lên tường, / ngón tay vẫn đặt trên chuông.
— Bức Lệ chung kia, / châu ban?
— Ta thề: / châu ban, / có ấn châu.
Chuông im.
Hắn kiểm nguồn gốc, / không kiểm từng chữ. / Bản châu ban, hắn thuộc lòng từ phủ thành. // Hắn không biết châu từng cho trấn này thêm ba chữ.
Hai bên lập thệ. / Mạc Tư: / nhượng ruộng tổ vĩnh viễn, không đòi lại, không hại bên mua. / Khuất Hoành: / không hại bên bán và thân quyến. // Ngoài đồng, ấn tổ khẽ rung, / đổi sang huy hiệu họ Khuất.
Ra tới cửa, Mạc Tư quay lại.
— Khuất thiếu chủ. / Cầu ở phủ thành, / có cao không?
Nụ cười của Khuất Hoành tắt. // Kẻ này biết chuyện lão Tống, / lại biết chữ. / Người cẩn thận không để thứ ấy sống. // Biết thì đã sao. / Luật đứng về phía hắn.
```

**`VO_C09` — Cảnh 9 — Hai bên chuẩn bị** (ước tính 31s; 78 chữ)

```text
Chiều đó, ba mươi linh thạch, / đủ tiền thuốc nửa năm cho mẹ ở phủ thành, / đổi thành một lá Đồng Thuẫn phù. // Mẹ và em gái được gửi sang nhà hàng xóm đầu trấn.
Ở quán trọ, Phùng Cửu cúi đầu:
— Thiếu chủ, thuộc hạ xin nghỉ một đêm. / Việc riêng.
Khuất Hoành không ngẩng lên:
— Đi đi. / Đừng nói với ta là việc gì.
Không tự tay. / Không sai khiến. // Ở phủ thành, / thế là sạch.
```

**`VO_C10` — Cảnh 10 — Đêm thứ ba** (ước tính 75s; 192 chữ)

```text
Đêm thứ ba. // Mạc Tư ngồi một mình giữa sân, / ngọn đèn dầu đặt trên chiếc bàn khế đã vá.
Phùng Cửu bước qua cổng.
Bên kia đường, trên mái nhà, Khuất Hoành khoanh tay đứng. / Như trên cây cầu năm ngoái. // Người cẩn thận chỉ tin cái xác mình tận mắt thấy.
Mạc Tư nói to, đủ cả phố nghe:
— Khuất Hoành. / Gọi hắn về. / Vẫn còn kịp, / cho cả ngươi.
Khuất Hoành mỉm cười.
— Ta có sai hắn đâu. / Ta chỉ đứng xem.
Kiếm rời vỏ. //
Ánh đồng bùng lên quanh Mạc Tư. / Lá phù vỡ vụn, đỡ trọn một kiếm. // Ba mươi linh thạch của Mạc Tư, / vỡ dưới mắt Khuất Hoành. // Ở Hạ Tân, / thế đã là hại. // Cùng lúc ấy, từ phía Lập Thệ Đường, / Chuông Thệ kêu. //
Trên mái nhà, Khuất Hoành ôm ngực. / Những đường sáng dưới da hắn rạn ra như đồ sứ. / Mạch đạo đúc suốt mười năm vỡ từng khúc. // Hắn trượt khỏi mái, / rơi xuống mặt đường.
Phùng Cửu bỏ kiếm, lao tới, áp tay vào lưng chủ, dồn linh lực giữ mạng. // Kẻ trung thành chỉ có một lựa chọn.
```

**`VO_C11A` — Cảnh 11 — Ba chữ (phần A)** (ước tính 20s; 47 chữ)

```text
Đường chủ Úc tới trước khi tiếng chuông tắt.
Khuất Hoành thở ra từng chữ:
— Ta… / không tự tay… / không sai khiến…
— Dòng mười bảy, / lão Úc nói. / Bản của trấn Hạ Tân. //
Hại: / gồm tự tay, sai khiến, / ngầm cho phép. //
Ba chữ. // Ngầm. / Cho. / Phép.
```

**`VO_FB1` — Cảnh 11 — Flashback 1** (ước tính 3s; 10 chữ)

```text
(vọng lại) Đứng nhìn mà không đuổi, cũng là hại.
```

**`VO_C11B` — Cảnh 11 — phần B** (ước tính 13s; 34 chữ)

```text
Ở phủ thành, / đứng trên cầu xem người chết đuối là sạch. // Ở Hạ Tân, từ ngày con dê ăn trụi vườn đào, / đứng trên mái nhà xem người ta rút kiếm, / là hại.
```

**`VO_FB3` — Cảnh 11 — Flashback 2 + 3** (ước tính 5s; 9 chữ)

```text
(vọng lại) — Ta thề: châu ban, có ấn châu.
```

**`VO_C11C` — Cảnh 11 — phần C** (ước tính 28s; 76 chữ)

```text
Ấn tổ bắt hắn ký ở đây. / Hắn hỏi bức tường từ đâu ra, / không hỏi nó viết gì. // Mạc Tư không sửa một chữ. / Hắn chỉ để kẻ thù làm đúng điều hắn vẫn làm.
Mạch đạo vỡ nát. / Tu vi Khuất Hoành tan về Dẫn Khí tầng một, / cả đời không dựng lại được. // Phùng Cửu bị nha dịch trấn giải đi, / tội mưu sát.
Đêm ấy, // Chuông Thệ chỉ kêu cho một người.
```

**`VO_C12` — Cảnh 12 — Cái giá** (ước tính 71s; 181 chữ)

```text
Người kéo đến đầy phố. / Tống Cương chen lên đầu, tay nắm một hòn đá.
Hòn đá bay ra. / Mạc Tư bước lên một bước. / Đá đập vào trán hắn.
— Sao anh lại…
— Ta cũng đã thề không hại hắn. / Theo Lệ chung trấn Hạ Tân.
Ba chữ ấy trói cả hai người. // Thấy người khác hại Khuất Hoành mà không ngăn, / Mạc Tư cũng phạm thề. / Vì thế đêm nay hắn đã lên tiếng cảnh báo. // Và từ nay tới hết đời, / hễ thấy ai hại kẻ suýt giết mình, / Mạc Tư phải đứng chắn.
Sáng hôm sau, hắn dắt Mạc Hòa ra bờ ruộng tổ. / Ấn tổ dưới đất đã mang huy hiệu họ Khuất. // Lời thề của hắn còn đó: / không đòi lại, / vĩnh viễn. // Trăm năm họ Mạc, / khép lại dưới chữ ký của chính hắn.
— Anh thắng rồi à?
Mạc Tư nhìn mắt suối lần cuối.
— Anh trả đủ rồi. //
Hắn quay về Lập Thệ Đường, / ngồi vào bàn khế góc trái, / mài mực. // Sau lưng hắn, bức Lệ chung vẫn treo đó. /// Không ai đọc.
```

### 7.4 Đo thời lượng (bắt buộc trước khi review VID, gỡ tag `[CẦN XÁC MINH]`)
1. Đặt đủ 14 file `VO_*` vào `assets/vo/`.
2. Chạy `./build.sh --check`. Script in ra:
   - bảng từng đoạn: thời lượng ước tính, thời lượng giọng thật, thời lượng thật trong video, số chữ, chữ/phút;
   - tốc độ đọc trung bình và tổng thời lượng;
   - mốc chương cho mô tả YouTube.
3. Ghi kết quả vào mục 14 của file này. Báo điều phối viên để gỡ tag `[CẦN XÁC MINH]` về tốc độ đọc trong CNT-001.
4. **Nếu tổng > 12:00** (script in dòng "!! TỔNG > 12:00"), áp dụng danh sách cắt dự phòng của CNT-001 theo thứ tự, mỗi lần cắt chỉ thu lại file của đúng đoạn đó rồi chạy lại `--check`:
   1. C2: bỏ "viết thuê ba đồng một tờ" (−6 chữ) → thu lại `VO_C02`.
   2. C7: bỏ "Mẹ ngươi, ta cũng chẳng cần đụng tới." (−8 chữ) → thu lại `VO_C07`.
   3. C10: bỏ "Như trên cây cầu năm ngoái." (−6 chữ) → thu lại `VO_C10`. Giữ nguyên shot C10-S04 (hình cây cầu) để giữ ý.

   Mỗi lần cắt, xóa câu tương ứng trong `subtitles.srt`. Không cắt câu nào thuộc bảng cài cắm.
5. Cắt đủ 3 câu mà vẫn > 12:00 thì tăng tốc độ đọc lên 1,05. Vẫn vượt thì ghi câu hỏi vào `open-questions.md` cho content-creator, không tự cắt thêm.

---

## 8. Nhạc và SFX

Nguồn duy nhất: **thư viện âm thanh YouTube (YouTube Studio → Thư viện âm thanh)**.
- Ưu tiên lọc **"Attribution not required"** (không cần ghi công).
- Nếu chọn bài giấy phép Creative Commons: copy dòng ghi công YouTube cung cấp, dán vào mô tả video.
- Cột "Bài đã chọn" và "Giấy phép" bên dưới **để trống có chủ đích**: văn phòng không bịa tên bài. Chủ văn phòng nghe, chọn bài, rồi ghi tên bài, nghệ sĩ và loại giấy phép vào đây.
- Không dùng nhạc trong thư viện CapCut, nhạc từ TikTok hay nhạc thương mại.
- Trước khi bật kiếm tiền sau này, kiểm tra lại giấy phép từng bài `[CẦN XÁC MINH]`.

`build.sh` tự lặp hoặc cắt mỗi bài cho vừa đoạn, mờ vào 1,5 giây, mờ ra 2 giây, đặt ở mức dB ghi trong bảng, và tự hạ nhạc khi có giọng. **Từ ~8:42 đến ~8:47 (C10, tiếng Chuông Thệ) cố ý không có nhạc.**
| ID | Đoạn (ước tính) | File `assets/music/` | Mức | Thể loại / mood cần tìm trong Audio Library | Bài đã chọn | Giấy phép (ghi khi chọn) |
|---|---|---|---|---|---|---|
| M01 | 0:00–0:22 | `M01-hook.mp3` | -20 dB | Hook: drone/ambient tối, nhịp trầm chậm (Mood: Dark; Genre: Ambient/Cinematic) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M02 | 0:22–2:03 | `M02-mo-dau.mp3` | -22 dB | Mở đầu: bí ẩn, êm, tiết tấu chậm; ưu tiên nhạc cụ dây gảy/sáo nếu có (Mood: Calm/Dark; Genre: Ambient/Cinematic) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M03 | 2:03–2:29 | `M03-con-de.mp3` | -22 dB | Chuyện con dê: vui, nhẹ, pizzicato (Mood: Funny/Happy; Genre: Children's/Classical — chọn bài không trẻ con quá) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M04 | 2:29–3:47 | `M04-chuong-the.mp3` | -22 dB | Chuông Thệ + Tống Cương: bí ẩn chuyển căng (Mood: Dark; Genre: Cinematic) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M05 | 3:47–5:43 | `M05-don-ep.mp3` | -21 dB | Dồn ép: căng dần, ostinato, bộ dây trầm (Mood: Dramatic/Dark) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M06 | 5:43–7:50 | `M06-ky-khe.mp3` | -23 dB | Ký khế + chuẩn bị: hồi hộp tối giản, pulse; hạ sâu ở hai nhịp 'Chuông im' (Mood: Dark; Genre: Ambient) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M07 | 7:50–8:42 | `M07-dem-thu-ba.mp3` | -20 dB | Đêm thứ ba: build tới cao trào, cắt sạch trước tiếng chuông (Mood: Dramatic; Genre: Cinematic) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M08 | 8:47–10:14 | `M08-ba-chu.mp3` | -21 dB | Lật bài: cinematic tối, dâng, trang nghiêm (Mood: Dramatic/Inspirational nhẹ) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |
| M09 | 10:14–11:30 | `M09-cai-gia.mp3` | -22 dB | Cái giá & kết: buồn, lắng, piano/bộ dây (Mood: Sad/Calm) | _(điền)_ | _(YouTube Audio Library — Attribution not required / CC: ghi credit)_ |

SFX (cũng lấy từ thư viện âm thanh YouTube, mục Sound effects). Thiếu file SFX nào thì `build.sh` bỏ qua file đó và vẫn dựng tiếp.
| ID | Thời điểm (ước tính) | File `assets/` | Mô tả |
|---|---|---|---|
| X01 | 0:17 | `sfx/hit-tram.wav` | Hit trầm khi hiện BA CHỮ |
| X02 | 2:38 | `sfx/chuong-ngan.wav` | Chuông đồng ngân (tưởng tượng) |
| X03 | 3:48 | `sfx/lua-chay.wav` | Lửa cháy xa |
| X04 | 3:56 | `sfx/ban-do.wav` | Bàn gỗ đổ |
| X05 | 4:56 | `sfx/whoosh-tram.wav` | Sóng uy áp |
| X06 | 5:20 | `sfx/rac-kho.wav` | Tiếng 'rắc' khô thứ nhất (dùng tiếng cành/gỗ gãy, không dùng tiếng xương) |
| X07 | 5:21 | `sfx/rac-kho.wav` | Tiếng 'rắc' khô thứ hai |
| X08 | 6:56 | `sfx/ren-dat.wav` | Ấn tổ rung |
| X09 | 8:29 | `sfx/rut-kiem.wav` | Rút kiếm |
| X10 | 8:36 | `sfx/vo-khien.wav` | Khiên đồng vỡ |
| X11 | 8:42 | `sfx/chuong-the.wav` | CHUÔNG THỆ kêu (dài, vang) |
| X12 | 8:48 | `sfx/su-ran.wav` | Sứ rạn |
| X13 | 8:55 | `sfx/roi-thich.wav` | Rơi xuống đường |
| X14 | 9:25 | `sfx/whoosh-fb.wav` | Whoosh flashback |
| X15 | 9:41 | `sfx/whoosh-fb.wav` | Whoosh flashback |
| ECHO1 | 9:25 | `vo/VO_FB1.wav` | Tiếng vọng: 'Đứng nhìn mà không đuổi, cũng là hại.' (build.sh tự thêm echo) |
| ECHO3 | 9:43 | `vo/VO_FB3.wav` | Tiếng vọng: 'Ta thề: châu ban, có ấn châu.' (build.sh tự thêm echo) |
| X16 | 10:14 | `sfx/dam-dong.wav` | Đám đông, đuốc |
| X17 | 10:30 | `sfx/da-thich.wav` | Đá chạm (nhẹ) |

---

## 9. Phụ đề

- `subtitles.srt`: 191 dòng, tối đa 2 dòng x 42 ký tự, tốc độ đọc phụ đề tối đa ~17 ký tự/giây. Mốc thời gian **ước tính** từ số chữ và dấu ngắt của từng đoạn trong khung thời gian của CNT-001. **Phải căn lại sau khi có file giọng thật.**
- Khi dựng, `build.sh` tự căn lại theo độ dài từng file giọng (co giãn tuyến tính trong mỗi đoạn) và xuất `output/VID-001-youtube.vi.srt`. Phần căn tự động này chỉ gần đúng trong từng đoạn. Bước cuối: mở bản phụ đề trong YouTube Studio để chỉnh tay, **hoặc** dùng tính năng tự đồng bộ bản chép lời (auto-sync) của YouTube. Theo trang hỗ trợ, tính năng này áp dụng cho ngôn ngữ có nhận dạng giọng nói, trong đó có tiếng Việt.
- **Mặc định: tải lên làm phụ đề CC tiếng Việt**, không đốt vào hình, vì bản ffmpeg hiện có thiếu `libass`. Nếu muốn đốt phụ đề vào hình, có hai cách:
  - (a) Cài ffmpeg có libass rồi chạy `BURN_SUBS=1 ./build.sh` `[CẦN XÁC MINH cách cài trên Homebrew]`.
  - (b) Đưa video và file .srt vào CapCut để đốt phụ đề. Không dùng nhạc hay hiệu ứng của CapCut.

  Dùng font Be Vietnam Pro.
- Hai câu vọng trong flashback để chữ nghiêng (`<i>`).

---

## 10. Lớp chữ dựng (PNG 1920x1080 nền trong suốt)

Làm trong Canva hoặc Photopea, font Be Vietnam Pro. Thẻ tên và bảng luật nằm ở 2/3 trên của khung hoặc góc trên, nền mờ giấy Xuyến hoặc đen 60%. Chữ trắng hoặc be, điểm nhấn đỏ son. `build.sh` tự cho mỗi lớp mờ vào và mờ ra 0,3 giây. Lưu vào `assets/overlays/text/`.
| ID | Cảnh | Thời gian ước tính | File `assets/overlays/text/` | Nội dung |
|---|---|---|---|---|
| O01 | C01 | 0:17–0:22 | `O01-ba-chu.png` | BA CHỮ (lớn, giữa khung, màu đỏ son, font serif) |
| O02 | C02 | 0:30–0:35 | `O02-the-ten-mac-tu.png` | Thẻ tên: Mạc Tư — Dẫn Khí tầng 6 |
| O03 | C02 | 0:30–0:42 | `O03-dai-canh-gioi.png` | Dải nhỏ mép TRÊN: Dẫn Khí → Trúc Mạch → Ngưng Đan → Khai Phủ → Hóa Thần |
| O04 | C02 | 0:36–0:42 | `O04-the-ten-phung-cuu.png` | Thẻ tên: Phùng Cửu — Trúc Mạch sơ kỳ |
| O05 | C02 | 0:59–1:19 | `O05-luat-rieng.png` | Khung: LUẬT RIÊNG CỦA TRUYỆN — Ruộng tổ chỉ đổi chủ khi chủ cũ TỰ MIỆNG LẬP THỆ tại Lập Thệ Đường nơi đất nằm. Chủ cũ chết trước → đất chết. |
| O06 | C03 | 1:54–2:02 | `O06-theo-chu.png` | "Lời thề trói người theo CHỮ, không theo Ý." |
| O07 | C03 | 2:45–2:56 | `O07-bang-phan-phe.png` | Bảng: Thề dối → chuông kêu ngay | Việc hại xảy ra → chuông kêu, đường chủ tới | Dẫn Khí: thổ huyết | Trúc Mạch trở lên: mạch đạo nứt |
| O08 | C04 | 3:22–3:30 | `O08-nhan-phu-thanh.png` | Nhãn: Lệ chung phủ Tùng Lĩnh — dòng 17 |
| O09 | C04 | 3:38–3:47 | `O09-dong-thuan-phu.png` | Đồng Thuẫn phù — đỡ 1 đòn Trúc Mạch — 30 linh thạch |
| O10 | C05 | 3:50–3:56 | `O10-an-to-giu-dat.png` | "Ấn tổ giữ đất. Không giữ lúa." |
| O11 | C05 | 4:10–4:16 | `O11-the-ten-uc.png` | Thẻ tên: Đường chủ Úc — Ngưng Đan |
| O12 | C07 | 4:50–4:56 | `O12-the-ten-khuat-hoanh.png` | Thẻ tên: Khuất Hoành — Trúc Mạch đỉnh |
| O13 | C08 | 6:06–6:39 | `O13-the-doi-chuong-keu.png` | Góc trên phải, nhỏ: Thề dối → chuông kêu ngay |
| O14 | C11A | 9:22–9:25 | `O14-ngam.png` | NGẦM (lớn, vị trí trái) |
| O15 | C11A | 9:23–9:25 | `O15-cho.png` | CHO (lớn, vị trí giữa) |
| O16 | C11A | 9:24–9:25 | `O16-phep.png` | PHÉP (lớn, vị trí phải) |
| O17 | END | 11:25–11:30 | `O17-cta.png` | Bạn nhận ra ba chữ ấy từ phút thứ mấy? Để lại mốc thời gian ở bình luận. — dòng nhỏ: Hình ảnh và giọng đọc tạo bằng AI. |

---

## 11. Kế hoạch dựng

1. **Animatic sớm.** Có giọng đọc là chạy `./build.sh --animatic` ngay, chưa cần ảnh: asset nào thiếu sẽ thành khung xám. Dùng bản này để duyệt nhịp, lớp chữ và nhạc trước khi tốn công tạo ảnh.
2. **Ghép hình.** Ảnh tĩnh được phóng lên 3840x2160 rồi chạy Ken Burns (zoompan) ra 1920x1080.
   - Lớp chữ gắn vào cảnh (`assets/overlays/<SHOT>.png`) được ghép **trước** chuyển động nên chuyển động cùng bức tường.
   - Clip AI được scale về 1080p; clip ngắn hơn shot thì giữ khung cuối.
   - Các shot nối thẳng (hard cut). Mờ vào/ra ở đầu và cuối phim và ở một số shot đã ghi fx.
3. **Ghép tiếng.** Đặt từng file giọng vào đúng mốc đầu đoạn. Nhạc theo bảng ở mục 8, tự hạ khi có giọng. SFX và tiếng vọng flashback (aecho). Chuẩn hóa -14 LUFS.
4. **Lớp chữ màn hình** theo bảng ở mục 10, thời gian tự co giãn theo giọng thật.
5. **Xuất** `output/VID-001-youtube.mp4` và `output/VID-001-youtube.vi.srt`. Nhật ký lệnh nằm ở `build/commands.log`.
6. **Chỉnh nhịp:** sửa cột `est_dur` trong `edit/shots.tsv`. Tổng các shot của một đoạn phải bằng `est_dur` của đoạn đó trong `segments.tsv`; nếu lệch, script sẽ cảnh báo. Chạy lại `./build.sh`; script chỉ render lại shot có thay đổi. Đổi chuyển động hoặc fx thì chạy `FORCE=1 ./build.sh`.
7. **Nhãn AI:**
   - Mô tả video giữ nguyên dòng "Giọng đọc và toàn bộ hình ảnh trong video được tạo bằng công cụ AI…" (CNT-001).
   - Màn kết END-S01 có dòng nhỏ "Hình ảnh và giọng đọc tạo bằng AI".
   - Khi tải lên, tới mục **"Altered or synthetic content"**: nội dung là hoạt hình kỳ ảo, rõ ràng không giống thật, nên theo hướng dẫn của YouTube thường không bắt buộc bật. Tuy vậy vẫn phải đọc lại hướng dẫn tại thời điểm tải lên, và kiểm tra xem YouTube có tự gắn nhãn không.
   - Ảnh từ Google có watermark ẩn SynthID; giữ nguyên, không tìm cách xóa.
8. **Thiết lập tải lên:**
   - Đối tượng người xem: "Không, nội dung này không dành cho trẻ em". Không cần tự bật giới hạn độ tuổi (theo CR-001).
   - Chưa bật kiếm tiền.
   - Mốc chương: dùng danh sách `build/timeline/chapters.txt` do script in ra, thay cho mốc ước tính trong CNT-001.

Kiểm tra môi trường (2026-12-06): `which ffmpeg` → `/opt/homebrew/bin/ffmpeg`, ffmpeg 9.0.2 có `libx264`, `zoompan`, `xfade`, `sidechaincompress`, `loudnorm`; **không có** `libass` (filter `subtitles`) và `libfreetype` (filter `drawtext`). `ffprobe` và `python3` đều có. `build.sh` chạy được bằng bash 3.2 mặc định của macOS.

---

## 12. Đầu ra khác — thumbnail (2 phương án, không có Mạc Hòa)

| Loại | Kích thước | Ý tưởng | Prompt (ảnh nền, chữ thêm sau trong Canva) | Chữ trên thumbnail | File |
|---|---|---|---|---|---|
| Thumbnail A — "Ba chữ" | 1280x720 (JPG/PNG, dung lượng trong giới hạn YouTube, khoảng 2 MB `[CẦN XÁC MINH]`) | Mạc Tư cận nửa mặt ở 1/3 trái, nhìn thẳng, bình thản. Sau lưng là bức Lệ chung với ba khối nét trên một hàng **phát sáng đỏ son**. Nên ghép A01-wall thật thay vì để AI vẽ tường | `{S}, close-up of {MT} in the left third of the frame, calm piercing gaze toward the viewer, behind him a huge framed aged-paper notice panel with rows of faint ink strokes, three ink marks on one row glowing seal red, dramatic candle light, high contrast, empty space on the right for a title, no text, no letters, 16:9` | **BA CHỮ** (rất lớn, trắng viền đen, chữ "BA" đỏ son) + dòng nhỏ "kẻ thù tự ký tên" | `assets/thumbnails/THUMB-A.jpg` |
| Thumbnail B — "Ngón tay trên chuông" | 1280x720 | Khuất Hoành áo trắng cười tự tin, hai ngón tay đặt lên Chuông Thệ; một vệt rạn sáng mảnh trên gò má báo trước cái kết; nền tối, bức tường mờ | `{S}, medium close-up of {KH} with a confident smile placing two fingers on {BELL}, a faint thin glowing crack line running across his cheek like porcelain, dark background with a large blurred framed paper notice, dramatic rim light, empty space on the left for a title, no text, no letters, 16:9` | **THỀ ĐÚNG TỪNG CHỮ** (2 dòng, bên trái) | `assets/thumbnails/THUMB-B.jpg` |

Gợi ý: tải phương án A lên trước. Nếu YouTube Studio có tính năng thử nghiệm thumbnail (Test & compare) thì cho A và B chạy song song `[CẦN XÁC MINH tính năng khả dụng cho kênh]`.

---

## 13. Checklist bàn giao cho chủ văn phòng (làm theo thứ tự)

**A. Chuẩn bị**
- [ ] A1. Mở trang giá và điều khoản chính thức, xác nhận các mục `[CẦN XÁC MINH]` ở mục 2. Chọn công cụ. Phương án mặc định: Midjourney Standard 1 tháng + Vbee (hoặc ElevenLabs Starter). Tự đăng ký và tự thanh toán.
- [ ] A2. Tạo các thư mục con trong `assets/` như mô tả ở `assets/README.md` (đã tạo sẵn, chỉ cần kiểm tra).

**B. Giọng đọc trước (để đo thời lượng và làm animatic sớm)**
- [ ] B1. Thu thử 2 đoạn mẫu trên 2 công cụ giọng (mục 2c), chọn 1 giọng nam trầm giọng Nam.
- [ ] B2. Thu đủ 14 file `VO_*`, thêm `VO_FB1` và `VO_FB3` nếu muốn; cắt bớt khoảng lặng đầu/cuối; đặt vào `assets/vo/`.
- [ ] B3. Chạy `./build.sh --check`, ghi kết quả vào mục 14 của file này. Nếu > 12:00, làm theo mục 7.4.
- [ ] B4. Chọn nhạc (9 cue) và SFX trong thư viện âm thanh YouTube, đặt vào `assets/music/`, `assets/sfx/`; điền tên bài và giấy phép vào bảng ở mục 8.
- [ ] B5. Làm 17 lớp chữ PNG (mục 10) vào `assets/overlays/text/`.
- [ ] B6. Chạy `./build.sh --animatic`, xem `output/VID-001-animatic.mp4` để duyệt nhịp.

**C. Hình ảnh**
- [ ] C1. Tạo 8 character sheet (`prompts/prompts-full.md` → "Character sheet"), lưu vào `assets/ref/`.
- [ ] C2. Tạo C10-S01 trước làm **style frame**. Ưng rồi thì lưu `assets/ref/STYLE-FRAME.png` và dùng làm `--sref` cho mọi prompt sau.
- [ ] C3. Tạo tài sản cố định A01-plate, A03, A04, A05a; sửa A05a thành A05b. Tự vẽ L01 rồi gộp thành `A01-wall.png`. Làm lớp chữ gắn vào cảnh C04-S04, C11-S04, C11-S05.
- [ ] C4. Tạo 84 ảnh shot theo `prompts-full.md`, upscale, đặt tên đúng `assets/img/<SHOT>.png`. Ghép A01-wall vào 6 shot đã liệt kê ở mục 5.2.
- [ ] C5. Tự soát: không có chữ do AI vẽ trong hình (nếu có thì xóa bằng inpaint); không có máu; Mạc Hòa đúng điều kiện P1; tay trái Mạc Tư băng từ C07-S06 trở đi; mặt nhân vật giống sheet.
- [ ] C6. (Tùy chọn) Làm 4 clip Kling vào `assets/clips/`.
- [ ] C7. Làm 2 thumbnail vào `assets/thumbnails/`.

**D. Dựng và kiểm duyệt**
- [ ] D1. Chạy `./build.sh` → `output/VID-001-youtube.mp4` và `.vi.srt`. Xem trọn video, chỉnh `edit/shots.tsv` nếu cần.
- [ ] D2. Dán tóm tắt lệnh và kết quả đo vào mục 14 (Lệnh dựng đã chạy). Đổi trạng thái thành **Edited**.
- [ ] D3. Báo điều phối viên gửi **content-reviewer** review VID (mục 11 checklist, kiểm lại R2-1, R2-2, P1, chữ dòng 17, thời lượng). **Chưa đăng khi chưa Approved.**

**E. Đăng (chỉ chủ văn phòng)**
- [ ] E1. Tải lên: tiêu đề (phương án 1 trong CNT-001); mô tả (CNT-001) với mốc chương lấy từ `chapters.txt` và dòng ghi công nhạc CC nếu có; phụ đề `.vi.srt`; thumbnail A.
- [ ] E2. Chọn "Không dành cho trẻ em"; kiểm tra mục "Altered or synthetic content"; chưa bật kiếm tiền.
- [ ] E3. Ghim bình luận CTA (CNT-001).

---

## 14. Lệnh dựng đã chạy và công cụ thực tế (cập nhật 2026-12-06)

**Công cụ thực tế (thay cho mục 2, đề xuất ban đầu Midjourney/Vbee/Audio Library):** chủ văn phòng chọn phương án chạy local miễn phí, do điều phối viên cài và chạy trên máy (Apple M4, 16 GB):
- Ảnh: Animagine XL 4.0 (CreativeML OpenRAIL++-M) qua diffusers/MPS, `tools/gen_images.py`; ~3 phút/ảnh. Không giữ nhất quán nhân vật tốt như Midjourney, nên cần soát và tạo lại shot lệch (xem CR-002).
- Giọng: VieNeu-TTS v3 Turbo, preset "Thái Sơn" (nam, miền Nam), `tools/gen_vo.py`, chỉnh `atempo=0.9`. Giấy phép Apache 2.0 theo thẻ model, cần xác nhận trên repo chính thức (Q6).
- Chữ và bức Lệ chung: tự vẽ bằng Pillow (`tools/gen_overlays.py`), không dùng AI. Font hệ thống macOS.
- Nhạc nền và SFX: **tạm**, tổng hợp bằng ffmpeg. Thay bằng nhạc thư viện âm thanh YouTube trước khi đăng (Q4); giữ tên file.
- Môi trường Python: `tools/media/.venv-img`, `tools/media/.venv-tts` (ngoài thư mục dự án video).

**Đo giọng thật:** tổng 10:42, trung bình 166 chữ/phút (`./build.sh --check`). Dưới 12:00, gỡ `[CẦN XÁC MINH]` về tốc độ đọc.

**Đã dựng:** `./build.sh` ra `output/VID-001-youtube.mp4` (1080p, 30 fps) và `output/VID-001-youtube.vi.srt`. Bản v1 (2026-12-06) bị CR-002 yêu cầu sửa; v2 dựng lại sau khi tạo lại ảnh lỗi, sửa lớp chữ dòng 17, thay 6 shot tường bằng `fixed/A01-wall`.

ffmpeg: `/opt/homebrew/bin/ffmpeg` 9.0.2, không có libass/freetype nên không đốt phụ đề; phụ đề tải lên YouTube dạng CC.

---|---|---|
| … | … | … |
| **Tổng** | | |

---

## 15. Rủi ro và câu hỏi mở

| # | Vấn đề | Ảnh hưởng | Đề xuất |
|---|---|---|---|
| V1 | Giữ nhân vật giống nhau qua 84 ảnh | Người xem khó nhận ra nhân vật | Sheet và tham chiếu cho mọi shot có nhân vật. Shot nào lệch thì sửa bằng Nano Banana Pro. Ưu tiên bố cục xa, nghiêng hoặc quay lưng cho nhân vật phụ |
| V2 | AI vẽ chữ hoặc ký tự giả lên giấy, bảng, chuông | Vi phạm điều kiện "không để AI vẽ chữ" | Negative chặn chữ. Soát ở bước C5; có chữ thì xóa bằng inpaint |
| V3 | Giá và điều khoản công cụ thay đổi | Chi phí lệch | A1: xác nhận trước khi mua |
| V4 | TTS đọc sai tên Hán Việt hoặc ngắt câu lạ | Giảm chất lượng | Dùng từ điển phát âm; thu lại từng đoạn |
| V5 | Thời lượng > 12:00 | Vượt khung brief | Mục 7.4 |
| V6 | Q1 (hạn hoàn thành) vẫn mở | Không chặn | — |

## Nguồn (tra 2026-12-06)
- Midjourney — giá, quyền thương mại, Niji 7: [eesel.ai — Midjourney pricing 2026](https://www.eesel.ai/en/blog/midjourney-pricing), [DEV — Midjourney pricing 2026](https://dev.to/techsifted/midjourney-pricing-2026-basic-standard-pro-is-the-10-plan-enough-5gmo), [aitoolpick — Midjourney Pricing 2026](https://aitoolpick.org/blog/midjourney-pricing-2026/), [krater.ai — Midjourney Pricing 2026](https://krater.ai/blog/midjourney-pricing)
- Midjourney Omni Reference (chỉ V7): [Midjourney Docs — Omni Reference](https://docs.midjourney.com/hc/en-us/articles/36285124473997), [Midjourney Updates — Omni Reference](https://updates.midjourney.com/omni-reference-oref/), [blakecrosley.com — Midjourney guide (Niji 7, bên thứ ba)](https://www.blakecrosley.com/guides/midjourney)
- Nano Banana Pro: [Google Blog — Nano Banana Pro](https://blog.google/intl/en-mena/product-updates/explore-get-answers/nano-banana-pro-available-globally/), [Simon Willison — Nano Banana Pro (giá API)](https://feeds.simonwillison.net/2025/Nov/20/nano-banana-pro/), [TechCrunch — Nano Banana Pro](https://techcrunch.com/2025/11/20/google-releases-nano-banana-pro-its-latest-image-generation-model/?rand=8808), [fal.ai — Nano Banana Pro](https://fal.ai/nano-banana-pro)
- Kling: [eesel.ai — Kling AI pricing 2026](https://www.eesel.ai/en/blog/kling-ai-pricing), [PhotonPay — Kling AI pricing](https://www.photonpay.com/hk/blog/article/kling-ai-pricing?lang=en), [Atlas Cloud — Kling AI pricing](https://www.atlascloud.ai/blog/guides/kling-ai-pricing), [Metronome — Kling AI](https://metronome.com/pricing-index/kling-ai)
- Hailuo: [WaveSpeed — Hailuo AI pricing 2026](https://wavespeed.ai/blog/cost-and-billing/hailuo-ai-pricing-2026/), [MiniMax — video pricing](https://platform.minimax.io/docs/guides/pricing-video), [AI PriceCompare — Hailuo](https://aipricecompare.org/apps/hailuo-ai.html)
- Vbee: [vbee.vn](https://vbee.vn/), [Vbee — Bản cập nhật 04/2025 (giá API)](https://help.vbee.vn/docs/thong-bao/ban-cap-nhat-thang-04-2025), [quasa.io — lọc giọng theo vùng](https://quasa.io/vi/media/cach-lam-giong-doc-video-bang-vbee-ma-khong-de-ai-doc-sai-url), [App Store — Vbee AIVoice](https://apps.apple.com/app/id6737223131)
- ElevenLabs: [ElevenLabs — Pricing](https://www.elevenlabs.io/pricing), [ElevenLabs — API pricing](https://elevenlabs.io/pricing/api), [bigvu — ElevenLabs pricing 2026](https://bigvu.tv/blog/elevenlabs-pricing-2026-plans-credits-commercial-rights-api-costs/)
- FPT.AI: [FPT.AI — TTS pricing](https://docs.fpt.ai/docs/en/speech/documentation/tts-pricing), [MISA — Top 5 công cụ TTS 2026](https://amis.misa.vn/203941/cong-cu-ai-chuyen-van-ban-thanh-giong-noi/); Viettel AI: [viettelai.vn — TTS API](https://viettelai.vn/en/tin-tuc/api-chuyen-van-ban-thanh-giong-noi)
- YouTube Audio Library: [YouTube Help — Use music and sound effects from the Audio Library](https://support.google.com/youtube/answer/3376882), [YouTube Help — License types](https://support.google.com/youtube/answer/2797468)
- Phụ đề, auto-sync: [YouTube Help — Add subtitles & captions](https://support.google.com/youtube/answer/2734796), [YouTube Help — Translation & transcription glossary](https://support.google.com/youtube/answer/7296221)
- Nhãn AI, chính sách: [YouTube Help — Disclosing altered or synthetic content](https://support.google.com/youtube/answer/14328491), [Violent or graphic content](https://support.google.com/youtube/answer/2802008), [Child safety](https://support.google.com/youtube/answer/2801999?hl=en) (dẫn lại từ brief/CR-001)

## Lịch sử
| Ngày | Người | Thay đổi |
|---|---|---|
| 2026-12-06 | ai-video-producer | Tạo gói sản xuất VID-001 từ CNT-001 v2 (CR-001 vòng 2 Approved): style bible, 8 character sheet, 7 tài sản cố định, 99 shot, prompt đầy đủ, kế hoạch giọng/nhạc/SFX/lớp chữ, `subtitles.srt` ước tính, `build.sh` + `tools/timeline.py` (đã chạy thử trên asset giả ngoài dự án), 2 phương án thumbnail, checklist bàn giao. Trạng thái: Draft — chờ chủ văn phòng tạo asset. |

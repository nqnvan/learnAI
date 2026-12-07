---
name: content
description: Chạy một vòng sản xuất nội dung ở Tầng 2 — phòng Nội dung sáng tạo của My AI Office: lên ý tưởng → chủ văn phòng chọn → viết nội dung/kịch bản → kiểm duyệt → sản xuất video AI hoặc đầu ra khác → kiểm duyệt thành phẩm. Dùng khi chủ văn phòng muốn "làm nội dung", "lên ý tưởng", "làm video", "viết bài đăng", "chiến dịch truyền thông".
argument-hint: <chủ đề / chiến dịch> [kênh] [định dạng: bài viết|video|carousel]
---
# Vòng sản xuất nội dung (Tầng 2)

Đối số: `$ARGUMENTS`. Tầng 2 hoạt động độc lập với khối kỹ thuật Tầng 1 — không gọi PM/BA/Dev/QA, sản phẩm nằm trong `content/<chiến-dịch>/`, không nằm trong `projects/`.

1. **content-creator** — đặt slug chiến dịch, đọc `content/catalog.md`; viết `content/<chiến-dịch>/brief.md`. Thiếu mục tiêu/khán giả/kênh/giọng điệu → hỏi chủ văn phòng trước (gom thành một lượt hỏi).
2. Chủ văn phòng duyệt brief → `Approved`.
3. **content-creator** — viết `ideas.md` (≥ 5 ý tưởng, chấm điểm, đề xuất top 3).
4. **content-reviewer** — review nhanh `ideas.md` (mục 1, 6, 7, 10 của checklist), loại ý tưởng rủi ro.
5. Trình chủ văn phòng top 3 → chủ văn phòng chọn ý tưởng.
6. **content-creator** — viết `pieces/CNT-<số>-<slug>.md`.
7. **content-reviewer** — review → `reviews/CR-<số>-CNT-<số>.md`.
   - `Changes Requested` → quay lại bước 6 (tối đa 2 vòng, quá thì báo chủ văn phòng).
8. Nếu định dạng là video/ảnh: **ai-video-producer** — gói sản xuất `video/VID-<số>-<slug>/production.md` + `subtitles.srt`. Trình chủ văn phòng chạy prompt trên công cụ AI và đặt file vào `assets/`; có đủ asset thì ghép bằng ffmpeg ra `output/`.
9. **content-reviewer** — review thành phẩm video (đặc biệt mục 9, 11).
10. Báo cáo: đường dẫn nội dung/video đã duyệt, caption + hashtag sẵn để đăng, việc chủ văn phòng cần tự làm (tạo clip, đăng bài). Cập nhật `content/catalog.md`. Không ai trong văn phòng tự đăng lên kênh — chỉ chủ văn phòng đăng.

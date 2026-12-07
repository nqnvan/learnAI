# Trang học — Phòng học kỹ thuật

Trang web để chủ văn phòng học các khóa của phòng Đào tạo thay vì học trong chat.

- **Link (claude.ai, riêng tư):** https://claude.ai/artifact/2LHrjyh6G3hADDyKj5iRmx
- **Artifact slug:** `0acaa8be-858e-4fc4-aa9b-2f692ccedaf7`
- **Capabilities:** `db` + `user` (lưu tiến độ theo người học, Claude đọc được), `sample` (nút "Hỏi giảng viên", "Nhờ giảng viên chấm").
- **Bản offline:** mở `training/site/index.html` bằng trình duyệt (tiến độ lưu trong trình duyệt; không có hỏi/chấm bằng Claude).

## Trang có gì
- Lộ trình bài giảng → lab → quiz, % hoàn thành.
- Bài giảng: đọc, đánh dấu đã học, hỏi giảng viên về bài.
- Lab: checklist tiêu chí hoàn thành, ô bài nộp tự lưu, nhờ giảng viên chấm (Claude chấm theo rubric, không lộ lời giải), xem lời giải (có xác nhận).
- Quiz: làm từng câu, nộp → điểm theo LO, luật đạt (≥ 70%, ≥ 4/5 LO-2, câu ranh giới ủy quyền bắt buộc đúng), giải thích từng câu.
- Copy tiến độ dạng Markdown để ghi vào `training/learners/<người-học>/progress.md`.

## Cập nhật trang khi khóa học thay đổi
Chỉ khóa có syllabus `Published` được đưa lên trang.

```bash
node training/site/build.mjs
```

Sau đó xuất bản lại `training/site/index.html` lên artifact trên (publish_files với slug ở trên, base_version là version hiện tại). Không sửa `index.html` bằng tay: sửa `template.html` hoặc nội dung trong `training/courses/`, rồi build lại.

## Đọc tiến độ từ trang
Tiến độ lưu trong db của artifact, collection `progress`, mỗi người một doc `progress/<user-id>` với trường `state` (JSON: `{ "<COURSE-ID>": { done, labs, quiz: { answers, attempts } } }`). Dùng `db_list`/`db_get` với slug ở trên.

## Thành phần
- `build.mjs` — đọc `training/courses/*` (syllabus, lessons, labs, solutions, quiz, quiz-answers) → `index.html`.
- `template.html` — giao diện.
- `vendor/` — marked 12.0.2, DOMPurify 3.1.6 (nhúng thẳng để chạy offline). Mermaid 10.9.1 tải từ cdnjs khi có mạng.

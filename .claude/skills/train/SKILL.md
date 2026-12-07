---
name: train
description: Xây một khóa học kỹ thuật trong phòng Đào tạo của My AI Office — Training Manager viết đề cương, Giảng viên soạn bài/lab/quiz, chuyên gia (SME) review, Training Manager phê duyệt. Dùng khi chủ văn phòng muốn "tạo khóa học", "dạy về X", "đào tạo security/pentest/automation…".
argument-hint: <chủ đề> [trình độ 101|201|301] [đối tượng]
---
# Xây khóa học

Đối số: `$ARGUMENTS`. Thiếu trình độ → mặc định 101; thiếu đối tượng → chủ văn phòng.

1. **training-manager** — đọc `training/catalog.md`, `training/skill-matrix.md`; đặt mã `COURSE-ID` (ví dụ `SEC-101`, `PTEST-201`, `AUTO-101`), viết `training/courses/<COURSE-ID>/syllabus.md` (trạng thái `Draft`), thêm dòng vào catalog, chọn SME.
2. Trình đề cương cho chủ văn phòng xem nhanh (mục tiêu + danh sách bài). Chủ văn phòng đồng ý → đặt `Approved`. Muốn chỉnh → quay lại bước 1.
3. **training-instructor** — soạn `lessons/`, `labs/`, `labs/solutions/`, `quiz.md`, `quiz-answers.md`. Khóa lớn (> 4 bài) có thể chia nhiều lần gọi, mỗi lần vài bài.
4. **SME** (theo bảng trong `training-manager`) — review độ chính xác kỹ thuật, độ an toàn của lab, độ phủ LO → `training/courses/<COURSE-ID>/review.md` với kết luận `Approved` / `Changes Requested`.
   - `Changes Requested` → quay lại bước 3 với file review làm đầu vào (tối đa 2 vòng, quá thì báo chủ văn phòng).
5. **training-manager** — kiểm tra mỗi LO có lab/quiz kiểm tra, đặt syllabus `Published`, cập nhật catalog.
6. Cập nhật trang học: `node training/site/build.mjs` rồi xuất bản lại `training/site/index.html` lên artifact ghi trong `training/site/README.md`.
7. Báo cáo: mã khóa, số bài/lab/câu quiz, cách bắt đầu học (link trang học hoặc `/learn <COURSE-ID>`), ghi `office/changelog.md` nếu có thay đổi quy trình.

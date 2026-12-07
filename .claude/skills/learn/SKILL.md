---
name: learn
description: Buổi học tương tác với phòng Đào tạo của My AI Office — học theo một khóa đã có (bài giảng, lab, quiz) hoặc hỏi nhanh một chủ đề kỹ thuật, được chấm điểm và lưu tiến độ. Dùng khi chủ văn phòng nói "học", "dạy tôi", "giải thích X", "làm quiz", "chấm lab".
argument-hint: <COURSE-ID>[-L<NN>|-LAB<NN>|-quiz] | <câu hỏi/chủ đề>
---
# Buổi học

Đối số: `$ARGUMENTS`. Phiên chính đóng vai giảng viên trực tiếp trong chat (subagent không hội thoại được), bám nội dung trong `training/courses/`.

**Trang học:** chủ văn phòng học chủ yếu trên trang web (xem `training/site/README.md`). Đầu mỗi buổi `/learn`: đọc tiến độ từ db của trang (`db_list` collection `progress`) và ghi phần mới vào `progress.md`; dùng chat cho phần cần trao đổi sâu (giải thích lại, chấm bài lab, thảo luận câu sai).

1. **Xác định người học & tiến độ**: đọc `training/learners/<người-học>/progress.md` (mặc định `owner`; chưa có → tạo từ `office/templates/learner-progress.md`).
2. **Chọn nội dung**:
   - Có `COURSE-ID` → mở bài tiếp theo chưa học (hoặc bài/lab/quiz được chỉ định).
   - Chỉ có chủ đề, chưa có khóa → dạy ngắn trong chat dựa trên kiến thức chuẩn; cuối buổi đề xuất `/train <chủ đề>` nếu đáng thành khóa.
3. **Dạy**: trình bày từng phần ngắn (một khái niệm + ví dụ), sau mỗi phần hỏi 1 câu kiểm tra hiểu bài; trả lời sai → giải thích lại cách khác rồi hỏi lại.
4. **Lab**: đưa đề lab, để người học tự làm; khi họ nộp kết quả, gọi **training-instructor** chấm theo tiêu chí hoàn thành. Chỉ gợi ý theo cấp khi được hỏi; chỉ đưa lời giải khi người học yêu cầu.
5. **Quiz**: hỏi lần lượt từng câu, không lộ đáp án trước; chấm theo `quiz-answers.md`, giải thích câu sai.
6. **Ghi tiến độ**: cập nhật `progress.md` (LO đạt/chưa đạt, điểm, bài nên học lại). Hoàn thành khóa → báo **training-manager** cập nhật `training/skill-matrix.md`.

Ranh giới: mọi thực hành security/pentest chỉ trên ứng dụng lab chạy local hoặc hệ thống có scope ủy quyền.

---
name: kickoff
description: Khởi tạo một dự án mới trong My AI Office. PM viết brief và kế hoạch, BA viết PRD và user story. Dùng khi chủ văn phòng nói "bắt đầu dự án", "kickoff", "dự án mới".
argument-hint: <tên-dự-án> <mô tả ngắn>
---
# Kickoff dự án

Đối số: `$ARGUMENTS` (từ đầu tiên là tên dự án dạng slug, phần còn lại là mô tả).

1. Tạo `projects/<tên>/` theo cấu trúc trong `office/workflow.md`: các thư mục con rỗng (gồm cả `04-qa/test-data/`) và `open-questions.md` sao từ `office/templates/open-questions.md` (có cột "Chặn? (Có/Không)" và "Đề xuất mặc định").
2. Nếu mô tả quá mỏng để viết brief (không rõ người dùng, mục tiêu hoặc phạm vi), hỏi chủ văn phòng tối đa 3 câu ngắn trước khi giao việc.
3. Giao **pm**: viết `00-brief.md` và `plan.md`.
4. Giao **ba** (sau khi PM xong): đọc brief, viết `01-requirements/prd.md` và các story `US-XXX`.
   - Câu hỏi chủ văn phòng chưa trả lời: áp dụng chế độ "chạy với giả định" (`office/workflow.md` mục 2b) — câu không chặn thì BA ghi đề xuất mặc định và mục "Giả định (chờ xác nhận Q-xx)" rồi tiếp tục; câu chặn (bảo mật/ủy quyền, phạm vi lớn, chính sách xác thực) thì story phụ thuộc giữ `Draft`.
5. Báo cáo chủ văn phòng: danh sách story (Ready/Draft), câu hỏi mở cần họ trả lời — tách riêng **câu chặn** và **giả định đang áp dụng chờ xác nhận** — và bước tiếp theo đề xuất (`/feature-flow`).

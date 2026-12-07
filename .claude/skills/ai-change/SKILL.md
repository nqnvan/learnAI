---
name: ai-change
description: Chạy một thay đổi hạ tầng AI qua phòng AI của My AI Office — ai-manager tiếp nhận và phân tích ảnh hưởng, ai-developer làm bản đề xuất, ai-qa đánh giá/review, đạt chất lượng thì triển khai vào file thật và mọi file liên quan. Dùng cho BẤT KỲ cập nhật nào về agent, skill, workflow, template, prompt, hook, mô hình 3D văn phòng, trang học, công cụ nội bộ — kể cả khi chủ văn phòng chỉ nói "thêm/sửa/đổi X" mà X thuộc hạ tầng văn phòng.
argument-hint: <mô tả thay đổi> | <AIC-xxx> (tiếp tục)
---
# Thay đổi AI (AIC)

Đối số: `$ARGUMENTS`. Nếu là `AIC-xxx` → đọc `office/ai-changes/AIC-xxx-*/request.md` và tiếp tục từ bước theo trạng thái.

1. **ai-manager** — tạo `office/ai-changes/AIC-xxx-<slug>/request.md` (template `office/templates/ai-change-request.md`, ID kế tiếp trong `office/ai-changes/README.md`), viết tiêu chí chấp nhận, Grep tìm mọi file ảnh hưởng, phân loại mức độ, thêm dòng vào bảng trong README.
   - Mức `Lớn` → trình chủ văn phòng tóm tắt (thay đổi gì, file nào, rủi ro) và chờ đồng ý trước khi sang bước 2.
   - Câu hỏi chặn → dừng, báo chủ văn phòng.
2. **ai-developer** — làm bản đề xuất trong `proposed/` (giữ đường dẫn gốc) + `dev-notes.md`, tự kiểm tra; `request.md` → `In Review`.
3. **ai-qa** — review theo template `office/templates/ai-change-review.md` → `review.md`.
   - `Changes Requested` → quay lại bước 2 với review làm đầu vào (tối đa 2 vòng; quá thì báo chủ văn phòng).
4. **ai-manager** — khi `Approved`: ghi "Quyết định: Triển khai" trong `request.md`.
5. **ai-developer** — triển khai vào file thật + đồng bộ mọi file liên quan + dòng `office/changelog.md` (có mã AIC); `request.md` → `Deployed`.
   - Nếu đổi mã trang học `training/site/` → build lại và xuất bản lại theo `training/site/README.md`.
   - Nếu đổi `office/office-3d.html` mà nó đã được xuất bản thành artifact → xuất bản lại.
6. **ai-qa** — smoke check sau triển khai (file thật khớp `proposed/`, Grep không còn tham chiếu cũ), ghi vào `review.md`.
7. Báo cáo chủ văn phòng: mã AIC, đã đổi gì, file nào, kết quả review/eval. Xóa thư mục `proposed/` chỉ khi chủ văn phòng muốn; mặc định giữ lại làm lịch sử.

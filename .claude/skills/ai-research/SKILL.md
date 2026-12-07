---
name: ai-research
description: Đợt nghiên cứu thông tin AI mới của phòng AI trong My AI Office — ai-researcher tìm tin mới (mô hình, tính năng Claude Code, skill/plugin/MCP, công cụ AI cho QA/Dev/nội dung), đánh giá mức phù hợp với văn phòng; phát hiện đáng áp dụng được chuyển thành yêu cầu thay đổi /ai-change. Dùng khi chủ văn phòng hỏi "có gì mới về AI", "cập nhật AI", "nghiên cứu X có dùng được không", hoặc chạy định kỳ.
argument-hint: [chủ đề] (bỏ trống = quét tổng quát)
---
# Nghiên cứu AI

Đối số: `$ARGUMENTS`. Bỏ trống → quét tổng quát các mảng trong agent `ai-researcher`, ưu tiên tin kể từ đợt gần nhất trong `office/ai-research/README.md`.

1. **ai-researcher** — đọc `office/ai-research/README.md` (đợt trước, radar), `CLAUDE.md` và `office/changelog.md` để biết văn phòng đang có gì; nghiên cứu và ghi `office/ai-research/YYYY-MM-DD-<chủ-đề>.md` (mỗi phát hiện `AIR-xxx`: tóm tắt, nguồn + ngày, độ tin cậy, ai hưởng lợi, lợi ích/chi phí/rủi ro, kết luận); cập nhật README (bảng đợt nghiên cứu, radar, đề xuất chờ mở AIC).
2. Trình chủ văn phòng: tối đa 5 phát hiện đáng chú ý nhất, mỗi cái 1–2 dòng, đánh dấu cái được `Đề xuất áp dụng`.
3. Chủ văn phòng chọn đề xuất muốn làm → mỗi đề xuất chạy `/ai-change` (ai-manager mở AIC, điền cột AIC trong README). Không chọn → giữ trong bảng "Đề xuất chờ mở AIC".
4. Không cài đặt, tải file hay đăng ký dịch vụ nào trong skill này; việc đó (nếu cần) do chủ văn phòng làm hoặc xác nhận trong AIC.

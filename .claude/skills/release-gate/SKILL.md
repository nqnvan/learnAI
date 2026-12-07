---
name: release-gate
description: Họp Go/No-Go cho một bản phát hành trong My AI Office. QA Manager tổng hợp chất lượng, Dev Manager đánh giá độ sẵn sàng kỹ thuật, PM ra quyết định. Dùng khi hỏi "release được chưa", "go/no-go".
argument-hint: <tên-dự-án> [version]
---
# Release gate

Đối số: `$ARGUMENTS`.

1. Song song:
   - **qa-manager**: tổng hợp số liệu QA (độ phủ, pass rate, bug mở theo mức độ, test quarantine/Skipped và TC Blocked — nêu đích danh, perf/sec/pentest) và ký sign-off hoặc nêu điều kiện.
   - **dev-manager**: đánh giá độ sẵn sàng kỹ thuật (code review xong, migration, rollback, cấu hình, monitoring).
2. **pm**: viết `05-release/go-no-go.md` từ hai ý kiến trên, ra quyết định GO / NO-GO / GO có điều kiện kèm lý do.
3. Trình chủ văn phòng quyết định đề xuất. Quyết định cuối cùng thuộc về chủ văn phòng.
   - Pilot: Nếu dự án có trong `office/ai-evals/pilots/README.md` (đang pilot) → Điều phối viên ghi một dòng vào `log.md` của pilot (bước, bắt đầu/kết thúc, số vòng, số subagent, chi phí nếu có).

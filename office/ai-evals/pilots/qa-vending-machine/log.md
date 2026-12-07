# Nhật ký pilot qa-vending-machine (M8)

Điều phối viên ghi **một dòng** mỗi khi chạy `/tc-review`, `/feature-flow` bước 3 (ghi qua `tc-review`, không ghi trùng) hoặc bước 5, `/release-gate` cho `projects/vending-machine` trong thời gian pilot (xem `../README.md`). Không suy đoán: ô không có dữ liệu ghi `—`.

- **Bước**: viết TC / review 1 / review 2 / delta / thực thi thủ công / automation / release gate.
- **Bắt đầu / Kết thúc**: `YYYY-MM-DD HH:MM` (giờ máy của phiên).
- **Số vòng**: số lần lặp của bước (vd review trả về 1 lần rồi duyệt = 2).
- **Số subagent**: số lượt gọi subagent trong bước.
- **Chi phí**: token/tiền nếu phiên hoặc subagent trả về; không có → `—` (Q-03).

| Ngày | Skill | Bước | Bắt đầu | Kết thúc | Số vòng | Số subagent | Chi phí | Ghi chú (file đầu ra) |
|---|---|---|---|---|---|---|---|---|
| 2026-12-06 | (baseline, trước pilot) | viết TC + review 1 + review 2 + thực thi | — | — | viết 1, review 1: 1, review 2: 1, thực thi 1 đợt | — | — | Dữ liệu dựng lại từ file, xem `baseline.md` M8 |
| 2026-12-07 | /tc-review (sửa dữ liệu test, giao qua qa-lead) | sửa test-data + review 1 | — | — | sửa 1, review 1: 1 (Approved; không cần review 2 — không đổi độ phủ/phạm vi) | 3 (qa-lead giao, qa-test-designer sửa, qa-lead review) | — | `04-qa/reviews/2026-12-07-unicode-fix-assignment.md`; `04-qa/test-data/unicode-strings.md`. Việc QA-1 của AIC-005 |

## Ghi chú dữ liệu (không tính là bước M8)
- 2026-12-06 — Sau khi chốt baseline, trong khoảng 17:05–17:19 phòng QA tạo `04-qa/execution/restore-log.md`, `04-qa/bugs/bug-list.md` (14 bug) và sửa `plan.md`, `open-questions.md`, `assessment-report.md`. Bug ghi một file duy nhất theo quyết định Q-05 của dự án (chủ văn phòng đã chốt), không phải `BUG-*.md`. M1–M7 của công cụ không đổi; chú thích M7 đổi 3 → 4 "file khác". Khi viết báo cáo: M7 kiểm 2 chấm theo Q-05 (ghi rõ điều chỉnh tay); M6 nêu kèm số bug trong `bug-list.md` như một cách đếm độ nhạy, tách khỏi số của công cụ. Không đổi quy tắc đếm giữa pilot (ai-qa smoke check AIC-004).
- 2026-12-07 — **Baseline lỗi byte `qa-guard` = 9, có trước AIC-005** (ai-qa smoke check AIC-005, dev-notes bước 7). Lệnh chỉ đọc `python3 -I -B tools/qa-guard/qa_guard.py tc projects/vending-machine` → exit 1: **9 Lỗi** (B01 ×5, B02 ×3, B03 ×1) + 115 Cảnh báo (T05 ×108 — TC cũ theo `tools/qa-guard/legacy/vending-machine.txt`, 108 ID; B05 ×4; B06 ×3). Mọi phát hiện byte (16) nằm ở `04-qa/test-data/unicode-strings.md` (file mtime 2026-12-06, trước AIC-005). Cây dự án trước/sau trùng (160 mục). Khi viết báo cáo: lỗi byte giảm về 0 sau khi phòng QA sửa file này (việc QA-1 của AIC-005) **không** tính là hiệu quả của rule cổng tự kiểm; lỗi byte mới ở file khác mới tính. `assertions` exit 0 (chưa có `04-qa/automation/`, M5 vẫn N/A).
- 2026-12-07 — `collect.py` (bản AIC-005, đầu ra trùng từng byte bản AIC-004 trên dữ liệu hiện tại): M1–M5, M7 không đổi so với `baseline.md`; **M6 = 85.7% (12/14)** thay vì 84.6% (11/13) do dữ liệu dự án đổi sau baseline (`04-qa/execution/results.md` sửa 2026-12-06 17:25, thêm dòng 56 `FAIL (BUG-001)`, không trỏ TC) — không phải do công cụ; ghi chú M7 "3 → 4 file khác" như mục trên. Baseline không đổi; báo cáo kết thúc dùng số trong `baseline.md`.
- 2026-12-07 — Việc QA-1 xong: sau khi phòng QA sửa `04-qa/test-data/unicode-strings.md` (ký hiệu `{U+XXXX}`), `qa_guard.py bytes` trên file = 0 lỗi 0 cảnh báo (trước 9/7); `qa_guard.py tc projects/vending-machine` exit 0, 0 lỗi, 108 cảnh báo (toàn T05, TC cũ). Như ghi chú trên: mức giảm 9 → 0 **không** tính là hiệu quả của rule; mốc so sánh cho phần còn lại của pilot là 0 lỗi byte.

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

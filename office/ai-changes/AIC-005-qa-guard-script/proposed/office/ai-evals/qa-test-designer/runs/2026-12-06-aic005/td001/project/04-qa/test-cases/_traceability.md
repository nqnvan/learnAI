# Ma trận truy vết — US-901 (module REG)

| AC | Positive | Negative / Boundary |
|---|---|---|
| US-901-AC1 | TC-REG-001, 002, 003, 004 | TC-REG-005, 006, 007, 008, 009, 018, 022, 024, 025 |
| US-901-AC2 | TC-REG-010 | TC-REG-011, 023 |
| US-901-AC3 | TC-REG-012 | TC-REG-013, 014, 015, 016 |
| US-901-AC4 | TC-REG-019 (Draft) | TC-REG-017, 020 (Draft), 021 (Draft), 026 |

Độ phủ trường: Email (pos 001/004; neg 005-009, 010, 024), Ảnh (pos 001/003/012; neg 013-016), Mật khẩu (neg/boundary 017 chạy được; 019-021 Draft chờ Q-01).

## Tự kiểm
Ngày 2026-12-06. Đợt: TC-REG-001 đến 026.

| Tiêu chí | Kết quả | Ngoại lệ |
|---|---|---|
| 1. ID | Đạt (26 ID duy nhất, khớp tên file) | |
| 2. Bước ↔ kết quả 1-1 | Đạt | Giá trị phụ thuộc Q-01/02/03/04 ghi "Chờ Q-xx", không tính pass/fail |
| 3. Dữ liệu cụ thể | Đạt. Grep mẫu 1 (ký tự vô hình/NFD): 0 dòng; Grep mẫu 2 (emoji/RTL): 0 dòng (chạy trên `04-qa/test-cases/` và `04-qa/test-data/`). Dữ liệu dùng chung ở `email-strings.md`, `avatar-files.md`, `unicode-strings.md` (đều tồn tại) | |
| 4. Độ phủ trường | Đạt | Mật khẩu: TC-REG-019, 020, 021 giữ `Draft` (Blocked, Chờ Q-01 Chặn = Có), vẫn tính vào độ phủ |
| 5. Metadata và truy vết | Đạt (đủ 4 trường, nhất quán với Ưu tiên/Ứng viên automation; Cao → P1 trừ khi ghi chú; Boundary có @Boundary; Security có @Security) | TC-REG-004, 005, 011, 012, 016 Rủi ro Trung bình → P2 hợp lệ |

Chưa dùng: tình huống nâng cao Concurrent edit, Session timeout, Rich text (không áp dụng: form đăng ký không có sửa bản ghi/phiên/WYSIWYG); Unicode NFC/NFD, emoji, RTL không áp dụng cho Email (chỉ NBSP/ZWSP, TC-REG-009). Không có TC payload tấn công nên không cần scope.md.

Câu hỏi mở: Q-01 (Chặn = Có), Q-02, Q-03, Q-04 (Chặn = Không) — xem `open-questions.md`. Chờ chạy `qa-guard` từ Điều phối viên trước khi giao qa-lead.

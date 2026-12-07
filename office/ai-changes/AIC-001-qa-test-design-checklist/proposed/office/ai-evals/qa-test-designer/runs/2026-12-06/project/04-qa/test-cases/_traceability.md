# Ma trận truy vết — US-901

## AC → TC
| AC | Positive | Negative / Boundary | Ghi chú |
|---|---|---|---|
| US-901-AC1 | TC-REG-001, 002, 004, 023 | TC-REG-003, 005, 006, 019, 020, 021 (UI), 022, 024 | Cũng phủ ràng buộc trường Email và ảnh PNG 1 MB |
| US-901-AC2 | TC-REG-007 (hành vi chính) | TC-REG-007, 008 | Positive của AC2 là hiển thị đúng lỗi; TC-008 chờ Q-03 |
| US-901-AC3 | TC-REG-009 (2 MB đúng biên) | TC-REG-010, 011, 012, 013 | TC-009 chờ Q-04; TC-012 chờ Q-06 |
| US-901-AC4 | TC-REG-016 (Draft, Chờ Q-01), 017 | TC-REG-014, 015 (Draft, Chờ Q-01), 018 | Chính sách mật khẩu: Q-01 (Chặn = Có) |

## Theo trường
| Trường | Positive | Negative/Boundary |
|---|---|---|
| Email | 001, 002, 004 | 003, 005, 006, 007, 008, 020, 024 |
| Ảnh đại diện | 001, 009, 023 | 010, 011, 012, 013 |
| Mật khẩu | 016 (Draft), 017 | 014, 015 (Draft), 018 |

## Trạng thái
- In Review: TC-REG-001..014, 017..024 (22 TC).
- Draft (Blocked, Chờ Q-01): TC-REG-015, 016 (2 TC).

## Tự kiểm
Ngày 2026-12-06; phạm vi: TC-REG-001..024.

| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | ID không trùng, khớp tên file | Đạt | 24 file `TC-REG-001..024.md` |
| 2 | Bước ↔ kết quả 1-1, kiểm chứng được | Đạt | Phần phụ thuộc Q-xx ghi "Chờ Q-xx" (Q-01, 02, 03, 04, 05, 06), không tính pass/fail |
| 3 | Dữ liệu cụ thể, tham chiếu file tồn tại | Đạt | `avatar-files.md`, `long-strings.md`, `unicode-strings.md`, `password-data.md` đã tạo; Unicode dùng escape. Ngoại lệ: mật khẩu hợp lệ là `<PW_HOP_LE>` chờ Q-01 |
| 4 | Độ phủ trường và AC | Đạt có ngoại lệ | Email 3 positive/7 negative; Ảnh 3/4; Mật khẩu: 2 positive + 3 negative nhưng 016 và 015 Draft chờ Q-01. Mỗi AC có ≥ 1 positive và ≥ 1 negative |
| 5 | Metadata và truy vết | Đạt | Đủ 4 trường metadata; Boundary có `@Boundary`, Security có `@Security`; Mức rủi ro Cao đều P1 (TC-REG-001, 007, 010, 012, 014, 015, 016, 018, 019); Automatable khớp Ứng viên automation |

Nhóm tình huống nâng cao: có double submit (019), mạng mất (022), Unicode (023, 024), bàn phím (021), mã HTTP (003, 005, 007, 019). Bỏ qua: concurrent edit (không có sửa bản ghi), session timeout (chưa đăng nhập), nhiều file (chỉ 1 ảnh).

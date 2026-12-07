# Ma trận truy vết — US-901 Đăng ký tài khoản

## AC → TC
| AC | Positive | Negative / Boundary / Khác |
|---|---|---|
| US-901-AC1 | TC-REG-001, 002, 003, 004 (Chờ Q-04), 010 (Chờ Q-05), 011, 013, 029 (Draft), 038, 041 | TC-REG-014, 015, 016, 017, 018, 019, 020, 021 (Chờ Q-02), 024, 025, 034, 036, 040 |
| US-901-AC2 | TC-REG-022 | TC-REG-023 (Chờ Q-02), 033, 035 |
| US-901-AC3 | TC-REG-012 | TC-REG-005, 006, 007, 008 (Chờ Q-05), 009 (Chờ Q-05), 039 |
| US-901-AC4 | TC-REG-029 (Draft, Chờ Q-01) | TC-REG-026, 027 (Draft), 028 (Draft), 030 (Draft), 031 (Draft), 032 (Draft), 037 |

Vai trò: story chỉ có khách truy cập (chưa đăng nhập), không có vai trò phân quyền, không viết TC phân quyền.

## Độ phủ theo trường
| Trường | Positive | Negative / Boundary |
|---|---|---|
| Email (bắt buộc, duy nhất, max 100) | 001, 013, 041 | 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 024, 025, 040 |
| Mật khẩu (bắt buộc, chính sách Q-01) | 029 (Draft) và mọi TC tạo tài khoản dùng PW_VALID | 026; 027, 028, 030, 031, 032 (Draft, Blocked Q-01) |
| Ảnh đại diện (tùy chọn, JPG/PNG, max 2 MB) | 001, 002, 003, 004, 010, 011, 012 | 005, 006, 007, 008, 009, 039 |

## Danh sách TC và trạng thái
- In Review (35): TC-REG-001 đến 026, 033 đến 041.
- Draft / Blocked Q-01 (6): TC-REG-027, 028, 029, 030, 031, 032.

## Tự kiểm
Ngày 2026-12-06. Đợt viết: TC-REG-001 đến TC-REG-041.

| Tiêu chí | Kết quả | Ngoại lệ / ghi chú |
|---|---|---|
| 1. ID không trùng, khớp tên file | Đạt | 41 file TC-REG-001..041 |
| 2. Bước ↔ kết quả 1-1, kiểm chứng được | Đạt | Giá trị cần Q-xx ghi "Chờ Q-xx" kèm đề xuất mặc định (Q-02 đến Q-06) |
| 3. Dữ liệu cụ thể, Unicode bằng `{U+XXXX}` | Đạt | Grep ký tự vô hình/hướng/tổ hợp: 0 dòng; Grep emoji/RTL: 0 dòng; Grep gạch chéo ngược trong `04-qa`: 0 dòng. File dữ liệu tồn tại: `04-qa/test-data/unicode-strings.md`, `long-strings.md`, `avatar-files.md` (đã kiểm độ dài email 99/100/101 bằng Grep). Lưu ý: các file ảnh nhị phân (AV-01..AV-11) là đặc tả kèm cách tạo, chưa phải file thật |
| 4. Độ phủ trường và AC | Đạt có ngoại lệ | Mật khẩu: TC-REG-027, 028, 029, 030, 031, 032 giữ Draft (Blocked Q-01, Chặn = Có) nhưng vẫn tính vào độ phủ; mỗi AC có ≥ 1 positive + ≥ 1 negative |
| 5. Metadata và truy vết | Đạt | Đủ 4 trường; mọi TC mức Cao đều P1; `Loại = Boundary` đều có `@Boundary`; Security có `@Security` |

Không áp dụng (có lý do): phân quyền (chỉ khách), session timeout (chưa đăng nhập), concurrent edit (không có sửa bản ghi), hiện/ẩn mật khẩu và xác nhận mật khẩu và dán (không có trong story), OTP, nhiều file ảnh (một ô chọn), Unicode NFC/NFD trong email (chờ BA nói có hỗ trợ email quốc tế hay không, ghi nhận để hỏi cùng Q-03), payload tấn công (không viết, không cần scope.md).

Chờ `qa-guard` (Điều phối viên chạy `python3 -I tools/qa-guard/qa_guard.py tc <dự án>`) trước khi giao `qa-lead`.

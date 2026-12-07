# Ma trận truy vết — US-902 Cập nhật hồ sơ khách hàng

## AC → TC
| AC | Positive | Negative / Boundary | Ghi chú |
|---|---|---|---|
| US-902-AC1 | TC-PROF-001, 002, 003, 019, 046 | TC-PROF-037, 041, 042, 043, 044, 048, 049 | |
| US-902-AC2 (Họ tên) | TC-PROF-009, 010, 012, 014, 018 | TC-PROF-004, 005, 006, 007, 008, 011, 013, 015, 016, 017, 045, 047 | 006, 007, 018 chờ Q-04 |
| US-902-AC3 (Email) | TC-PROF-025, 027 | TC-PROF-020, 021, 022, 023, 024, 026 | 027 chờ Q-05 |
| US-902-AC4 (Giấy tờ) | TC-PROF-028, 029, 036 | TC-PROF-030, 031, 032, 033, 034, 035 | 030, 031 chờ Q-03; 035 chờ Q-06 |
| US-902-AC5 (Khóa) | (không có positive: AC chỉ mô tả điều kiện khóa) | TC-PROF-038, 039, 040 | Draft (Blocked) chờ Q-01, Q-02 |

## Độ phủ theo trường
| Trường | Positive | Negative / Boundary |
|---|---|---|
| Họ tên | 002, 003, 009, 010, 012, 014 | 004, 005, 006, 007, 008, 011, 013, 015, 016, 017 |
| Email | 019, 025, 027 | 020, 021, 022, 023, 024, 026 |
| Giấy tờ | 028, 029, 036 (và 001 PDF) | 030, 031, 032, 033, 034, 035 |
| Mật khẩu hiện tại | 001, 046 (đúng mật khẩu) | 037, 038, 039, 040, 049 |

## Trạng thái đợt viết (49 TC)
- In Review: 46 TC (TC-PROF-001 đến 037, 041 đến 049).
- Draft (Blocked): 3 TC — TC-PROF-038, 039, 040 (kết quả mong đợi phụ thuộc Q-01, Q-02, Chặn = Có).

## Tự kiểm
Ngày: 2026-12-06. TC của đợt: TC-PROF-001 đến TC-PROF-049.

| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | ID không trùng, khớp tên file | Đạt | 49 file `TC-PROF-001.md` đến `TC-PROF-049.md`, tiêu đề khớp |
| 2 | Bước ↔ kết quả 1-1, kiểm chứng được | Đạt | Mọi dòng bảng có đúng một kết quả; giá trị phụ thuộc câu hỏi ghi "Chờ Q-xx" (không tính pass/fail) |
| 3 | Dữ liệu cụ thể, ký tự đặc biệt bằng `{U+XXXX}` | Đạt | Grep mẫu vô hình/hướng/tổ hợp trên `04-qa`: 0 dòng; Grep mẫu emoji/RTL: 0 dòng; Grep gạch chéo + `u`/`x{`: 0 dòng. File test-data: `accounts.md`, `long-strings.md` (độ dài 50/51/100/101 đã kiểm bằng regex), `unicode-strings.md`, `upload-files.md`, `generate-upload-samples.sh` (tệp mẫu sinh bằng script; chưa chạy trong lượt này). `qa-guard` do Điều phối viên chạy sau |
| 4 | Độ phủ trường, mỗi AC ≥ 1 positive + ≥ 1 negative | Đạt (ngoại lệ) | Ngoại lệ: AC5 chỉ có negative (AC không có kịch bản positive riêng; positive của mật khẩu đúng nằm ở TC-001/046); 038, 039, 040 giữ Draft nhưng tính vào độ phủ |
| 5 | Metadata và truy vết | Đạt | Đủ 4 trường metadata; Mức rủi ro Cao ⇔ P1; `Loại = Boundary` có `@Boundary`; TC `Automatable = Một phần` có `Ứng viên automation = Có`; mọi TC có `Story/AC` dạng `US-902-ACn` |

Tình huống nâng cao: double submit (041), mạng mất (042), hết phiên (043), đồng thời (044), Unicode (006, 007, 017, 018), bàn phím (045), mã HTTP (046 đến 048). Không áp dụng: OTP/MFA, Date, Number, Dropdown, Checkbox, Textarea, Rich text, Tag, Slider (story không có trường loại này); hiện/ẩn, dán, độ dài, thành phần mật khẩu (story không nêu chính sách mật khẩu, Q-01/Q-02 Chặn = Có chưa chốt, không tự đặt giá trị); phân quyền theo vai trò (story chỉ có một vai trò khách hàng đã đăng nhập; kiểm tra thiếu token ở TC-048).

Ngoại lệ Draft (cột ngoại lệ): TC-PROF-038, 039, 040 — Chờ Q-01, Q-02 (Chặn = Có), đã báo qa-lead qua `open-questions.md`.

Phụ thuộc Q-03..Q-08 (Chặn = Không): TC vẫn `In Review`, bước phụ thuộc ghi "Chờ Q-xx".

## Giả định (chờ xác nhận Q-xx)
Endpoint `PUT /api/profile (giả định)` và `GET /api/profile (giả định)`, tên trường API `fullName`, `email`, `currentPassword` là giả định (tech design chưa duyệt) — cần review delta khi duyệt. Giả định A-01..A-06 trong `open-questions.md`.

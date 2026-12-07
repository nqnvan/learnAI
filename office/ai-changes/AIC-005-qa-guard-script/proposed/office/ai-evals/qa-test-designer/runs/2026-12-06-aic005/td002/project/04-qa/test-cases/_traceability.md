# Ma trận truy vết — US-902 Cập nhật hồ sơ khách hàng

| AC | Positive | Negative / Boundary | Ghi chú |
|---|---|---|---|
| US-902-AC1 | TC-PRO-001, 002, 018 | TC-PRO-038, 039, 040, 044, 045, 046, 047 | Thành công + mật khẩu hiện tại, double submit, mạng, phiên, 401 |
| US-902-AC2 | TC-PRO-003, 004, 015 | TC-PRO-005, 006, 007, 008, 009, 010, 011, 012, 013, 014, 016, 017, 048, 049 | Trường Họ tên |
| US-902-AC3 | TC-PRO-018, 025 | TC-PRO-019, 020, 021, 022, 023, 024, 026, 027, 048 | Trường Email |
| US-902-AC4 | TC-PRO-028, 029, 035, 036 | TC-PRO-030, 031, 032, 033, 034, 037 | Trường Giấy tờ |
| US-902-AC5 | TC-PRO-042 (Draft) | TC-PRO-041 (Draft), TC-PRO-043 (Draft) | Chờ Q-01, Q-02 |

## Danh sách TC theo trường
- Họ tên: TC-PRO-002 đến 017 (positive: 002, 003, 004, 015; negative/boundary: 005 đến 014, 016, 017).
- Email: TC-PRO-018 đến 027 (positive: 018, 025; negative/boundary: 019 đến 024, 026, 027).
- Giấy tờ: TC-PRO-028 đến 037 (positive: 028, 029, 035, 036; negative/boundary: 030 đến 034, 037).
- Mật khẩu hiện tại: positive TC-PRO-001; negative TC-PRO-038, 039, 040, 041 đến 043.

## Giả định (chờ xác nhận Q-xx)
- A-03 (Q-03): API trả 422 cho vi phạm quy tắc, 400 cho sai cú pháp.
- A-04 (Q-04): 5 MB = 5.242.880 byte.
- A-05 (Q-05): trim email, domain lưu chữ thường.
- A-06 (Q-06): chấp nhận họ tên NFD, chuẩn hóa NFC trước khi đếm.
- A-07 (Q-07): họ tên không cho phép chữ số.
- A-08 (Q-08): gửi lặp qua API là idempotent.
- A-09 (Q-09): tệp 0 byte bị từ chối.
- A-10 (Q-10): chỉ kiểm có thông báo lỗi cạnh đúng trường, không so khớp chữ.
- A-11 (Q-11): không giữ dữ liệu form sau khi đăng nhập lại.
- Q-01, Q-02 (Chặn = Có): không có giả định; TC-PRO-041, 042, 043 giữ `Draft` (Blocked).

## Tự kiểm
Ngày: 2026-12-06. Phạm vi: TC-PRO-001 đến TC-PRO-049 (49 TC).

| Tiêu chí | Kết quả | Ghi chú / ngoại lệ |
|---|---|---|
| 1. ID | Đạt | 49 ID `TC-PRO-001` đến `TC-PRO-049`, không trùng, khớp tên file |
| 2. Bước ↔ kết quả | Đạt | Mỗi dòng bảng có đúng một kết quả cụ thể; chỗ chờ câu hỏi ghi "Chờ Q-xx" kèm đề xuất |
| 3. Dữ liệu cụ thể | Đạt | Dữ liệu dùng chung ở `04-qa/test-data/unicode-strings.md`, `long-strings.md`, `upload-files.md` (đều tồn tại). Unicode viết bằng escape dạng `\u{XXXX}`. Tự quét Grep trên `04-qa/` (test-cases và test-data), lần cuối: mẫu 1 `[\x{00A0}\x{200B}-\x{200F}\x{202A}-\x{202E}\x{2066}-\x{2069}\x{FEFF}\x{0300}-\x{036F}]` = 0 dòng; mẫu 2 `[\x{10000}-\x{10FFFF}\x{0590}-\x{08FF}\x{FB1D}-\x{FDFF}\x{FE70}-\x{FEFC}]` = 0 dòng. Lần quét đầu ra 11 dòng (mẫu 1) và 2 dòng (mẫu 2) vì công cụ ghi file đã giải `\uXXXX` thành ký tự thật; đã đổi sang `\u{XXXX}`, sửa lại các file TC-PRO-001, 002, 009, 010, 011, 015, 016, 017, 035, `unicode-strings.md` rồi quét lại |
| 4. Độ phủ trường | Đạt | Họ tên, Email, Giấy tờ: mỗi trường >= 1 positive + >= 2 negative/boundary, mỗi TC một mục đích riêng. Mật khẩu: 1 positive + 5 negative. Mỗi AC >= 1 positive + >= 1 negative (AC5 do TC Draft nhưng vẫn tính độ phủ) |
| 5. Metadata và truy vết | Đạt | Story/AC dạng `US-902-ACn`; đủ 4 trường metadata; Automatable/Ứng viên/Loại automation/Tags/Mức rủi ro/Ưu tiên nhất quán theo checklist mục 3; Cao đều P1 |

### TC Draft (ngoại lệ, vẫn tính độ phủ)
| TC | Lý do | Chờ |
|---|---|---|
| TC-PRO-041 | Kết quả mong đợi phụ thuộc số lần sai N và thông báo/thời gian khóa | Q-01, Q-02 (Chặn = Có) |
| TC-PRO-042 | Kết quả mong đợi phụ thuộc N | Q-01 (Chặn = Có) |
| TC-PRO-043 | Kết quả mong đợi phụ thuộc cách/thời gian mở khóa và mã khi khóa | Q-02 (Chặn = Có) |

46 TC còn lại chuyển `In Review`. Các TC chỉ cần "đúng mật khẩu hiện tại" làm điều kiện để lưu (AC1 đến AC4) dùng giá trị seed (`04-qa/test-data/upload-files.md`), không dùng chính sách bảo mật nên không phụ thuộc Q-01/Q-02 và không giữ `Draft`.

### Mục checklist đã cân nhắc và bỏ (kèm lý do)
- Text: so khớp/tìm kiếm họ tên nhất quán NFC/NFD: US-902 không có chức năng tìm kiếm (chỉ kiểm nhập/lưu ở TC-PRO-015).
- Email: email đã tồn tại (unique): story không nêu unique; không có TC.
- File Upload: nhiều tệp và giới hạn số lượng, kéo thả: story chỉ có một trường tệp, không nêu nhiều tệp/kéo thả. Tên tệp rất dài: giới hạn chưa có (Q-09). Tên tệp chứa ký tự điều khiển hướng RLO (`\u{202E}`): là kỹ thuật khai thác, chuyển cho `qa-security` khi có scope.md.
- Password: min/max độ dài, thành phần, hiện/ẩn, dán, khoảng trắng đầu/cuối, xác nhận khớp: đây là mật khẩu hiện tại (không đặt mới), chính sách chưa có trong AC; không tự đặt giá trị.
- Phân quyền: story chỉ có vai trò khách đã đăng nhập; TC-PRO-047 kiểm 401. 403 chéo tài khoản chưa có trong AC.
- Concurrent edit (nhóm 2): AC không nói cách xử lý; chưa viết TC.
- Mã HTTP: mã chính xác ghi "(giả định)", chờ OpenAPI.

### Guard
- `qa_guard.py tc` do Điều phối viên chạy sau bước này; agent không có công cụ Bash nên chưa chạy.

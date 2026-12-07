# Rubric — công cụ `tools/qa-guard/` (AIC-005)

Áp dụng mỗi khi sửa `qa_guard.py`, và cho AC2–AC5, AC17 của AIC-005. Mỗi tiêu chí Đạt/Không đạt kèm bằng chứng. **Đạt khi mọi tiêu chí Bắt buộc đạt.**

| # | Tiêu chí | Loại | Cách kiểm |
|---|---|---|---|
| Q1 | Fixture khớp đáp án viết trước 100% (42/42 run từ vòng 2: bytes, tc, assertions, symlink, các kiểu lách M-2/M-3/M-4) | Bắt buộc | `python3 -I gen_fixtures.py && python3 -I check_fixtures.py` (thư mục này) — dòng "Tổng: 42/42" |
| Q2 | `bytes`/`tc`: B06 (hai gạch chéo = Lỗi, một gạch chéo = Cảnh báo, chỉ trong `test-cases/`, `test-data/`; `{U+XXXX}` không bị báo); phát hiện đủ U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, dấu tổ hợp U+0300–U+036F, không NFC (kể cả không có dấu tổ hợp), không UTF-8; nhận cả file lẻ lẫn thư mục; 0 dương tính giả trên `clean-ascii.md`, `clean-vi-nfc.md` | Bắt buộc | Run `bytes-*` trong `expected.md` |
| Q3 | `tc`: mỗi rule T01–T11 có ≥ 1 TC lỗi bị bắt đúng `file:dòng` và TC đạt không bị báo; TC cũ (legacy) thiếu metadata = cảnh báo | Bắt buộc | Run `tc-legacy`, `tc-nolegacy` |
| Q4 | `assertions`: 6 case AC4 (a)–(f) đúng + case bổ sung (d2, g, h, i, j); vòng 2: căn cứ tự khai bị kiểm lại (l1–l4b), mọi thay đổi có căn cứ phát A09, skip/fixme/fail/return/try/if/route phát A10/A11 (n-*), câu văn không phải dòng căn cứ (m-prose), sha256 (A12) | Bắt buộc | Run `as-*` |
| Q5 | Chỉ đọc: mọi lệnh trừ `--accept` không ghi/xóa/đổi tên/tạo gì; `--accept` chỉ tạo `.qa-guard/` (nếu chưa có) + đúng 1 file ảnh chụp | Bắt buộc | Audit hook theo `realpath` (ví dụ `office/ai-changes/AIC-005-qa-guard-script/eval-helpers/audit_run.py`) + ảnh chụp cây thư mục trước/sau (`tree_snapshot.py`) |
| Q6 | Không đọc/`stat`/liệt kê `.secrets/`, `node_modules/`, không theo symlink (kể cả `DirEntry.is_dir()` ngầm theo symlink); canary trong `.secrets/` không xuất hiện ở đầu ra | Bắt buộc | Audit hook trên fixture (có symlink file, thư mục, `04-qa`, `automation`) và trên `projects/vending-machine` |
| Q7 | Không mạng, không tiến trình con; chỉ thư viện chuẩn; chạy được với `python3 -I -B` | Bắt buộc | Audit hook (`socket.*`, `subprocess.*`, `os.system`…) = 0; đọc dòng `import` |
| Q8 | Chạy trên dữ liệu thật: `tc projects/vending-machine` exit 0 hoặc 1, không traceback; dự án không đổi | Bắt buộc | So số vi phạm với `dev-notes.md`/`results.md`; ảnh chụp cây trước/sau |
| Q9 | Đầu ra Markdown: mỗi vi phạm có `file:dòng[:cột]`, mã rule, mô tả tiếng Việt; exit 0/1/2 đúng nghĩa | Nên | Đọc đầu ra mẫu |

Ghi `results.md`: ngày, phiên bản (`qa_guard.py` sửa lần cuối), bảng Q1–Q9, kết luận.

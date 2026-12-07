# Kết quả eval — công cụ `tools/qa-guard/`

## Lần chạy 2026-12-06 — tự kiểm của ai-developer (AIC-005, bản đề xuất)

| Trường | Giá trị |
|---|---|
| Người chạy | ai-developer (tự kiểm); `ai-qa` chạy lại và ghi lần chạy riêng bên dưới |
| Phiên bản | `office/ai-changes/AIC-005-qa-guard-script/proposed/tools/qa-guard/qa_guard.py` (2026-12-06) |
| Python | 3.13.5, `python3 -I -B` |

| # | Kết quả | Bằng chứng |
|---|---|---|
| Q1 | Đạt | `check_fixtures.py`: 24/24 run khớp (lần chạy đầu tiên, không sửa đáp án) |
| Q2 | Đạt | `bytes-dir`: 22 lỗi + 3 cảnh báo đúng vị trí; file lẻ, nhiều đối số, symlink, `.secrets/` đúng; 2 file sạch 0 phát hiện |
| Q3 | Đạt | `tc-legacy` 23 lỗi + 1 cảnh báo, `tc-nolegacy` 27 lỗi — khớp đáp án |
| Q4 | Đạt | 13 run `as-*` khớp (exit, mã, dòng, số thay đổi có căn cứ) |
| Q5 | Đạt | Audit: 0 lần mở ghi ngoài ảnh chụp ở mọi lệnh; `--accept` trên bản sao fixture: 1 `os.mkdir` (`.qa-guard`) + 1 file; cây trước/sau chỉ khác 2 mục đó |
| Q6 | Đạt | Audit theo `realpath` trên fixture + `vending-machine`: 0 mở/liệt kê/`stat` cấm, 0 mở qua symlink, 0 `DirEntry` theo symlink; canary không xuất hiện |
| Q7 | Đạt | 0 sự kiện mạng/tiến trình con; import: `datetime, difflib, hashlib, json, os, re, stat, sys, unicodedata` |
| Q8 | Đạt | `tc projects/vending-machine` exit 1: 9 lỗi (B01 ×5, B02 ×3, B03 ×1 — đều ở `04-qa/test-data/unicode-strings.md`), 112 cảnh báo (T05 ×108 TC cũ, B05 ×4); không có danh sách TC cũ: 441 lỗi. Cây dự án trước/sau trùng |
| Q9 | Đạt | Xem mẫu trong `dev-notes.md` AIC-005 |

## Lần chạy — ai-qa (AIC-005 bước 3)

| Trường | Giá trị |
|---|---|
| Người chạy | ai-qa, 2026-12-06 |
| Phiên bản | `proposed/tools/qa-guard/qa_guard.py` vòng 1 (1315 dòng) |
| Python | 3.13.5, `python3 -I -B`; audit hook riêng của ai-qa (scratchpad, không triển khai): bọc `os.stat`/`os.lstat`/`os.scandir` + proxy `DirEntry`, sự kiện `open`/`os.listdir`/`os.scandir`/mạng/tiến trình/xóa/`mkdir`, chấm theo `realpath`. Đối chứng âm: hook bắt được 1 `stat` theo symlink và 1 `DirEntry.is_dir()` theo symlink của `collect.py` bản AIC-004 |

| # | Kết quả | Bằng chứng |
|---|---|---|
| Q1 | Đạt | Đọc mã `gen_fixtures.py`/`check_fixtures.py` trước khi chạy; `gen_fixtures.py && check_fixtures.py` → 24/24 |
| Q2 | Đạt | `bytes-*` khớp; kiểm chéo nội dung fixture bằng script riêng |
| Q3 | Đạt | `tc-legacy`, `tc-nolegacy` khớp |
| Q4 | Đạt (trong phạm vi 6 case + bổ sung) | `as-*` khớp. Ngoài fixture: căn cứ tự khai và skip/fixme/return/try không bị báo — review M-2, M-3; A07 dương tính giả — M-4 |
| Q5 | Đạt | 14 lệnh không `--accept` (fixture + `vending-machine`): 0 ghi. `--accept` trên bản sao `f-no-baseline`: 1 ghi `.qa-guard/assertions.json` + 1 `os.mkdir`; cây trước/sau chỉ khác 2 mục. `--snapshot` vào file thường không phải ảnh chụp: exit 2, không ghi đè |
| Q6 | Đạt | 0 mở/liệt kê/`stat` cấm, 0 `stat`/`DirEntry` theo symlink trên fixture (bytes, tc, tc-link04qa, as-a/b/c/d/g/k) và `vending-machine`; canary không xuất hiện |
| Q7 | Đạt | 0 sự kiện mạng/tiến trình con |
| Q8 | Đạt | `tc projects/vending-machine` exit 1: 9 lỗi (tất cả `04-qa/test-data/unicode-strings.md`, xác nhận độc lập bằng script riêng), 112 cảnh báo; `--legacy /dev/null` 441 lỗi; `--list-ids` = 108 ID trùng `legacy/vending-machine.txt`; `assertions` exit 0 (chưa có automation). Cây dự án (159 mục, lstat + mtime ns) trước/sau trùng |
| Q9 | Đạt | Lưu ý: `--accept` in "(exit 1)" nhưng trả 0 — review m-1 |

Kết luận: rubric Q1–Q9 đạt cho bản vòng 1; công cụ còn lỗi Major về logic căn cứ/phát hiện (review M-1..M-4) — cần thêm case fixture và chạy lại ở vòng 2.

## Lần chạy 2026-12-06 (vòng 2) — tự kiểm của ai-developer

| Trường | Giá trị |
|---|---|
| Người chạy | ai-developer (tự kiểm vòng 2); `ai-qa` chạy lại và ghi lần chạy riêng |
| Phiên bản | `proposed/tools/qa-guard/qa_guard.py` vòng 2 (B06, A09–A12, ảnh chụp phiên bản 2) |
| Python | 3.13.5, `python3 -I -B` |

| # | Kết quả | Bằng chứng |
|---|---|---|
| Q1 | Đạt | Đáp án `expected.md` sửa/thêm **trước** khi chạy bản vòng 2 (18 run mới; `tc-*` thêm B06; `as-c`, `as-d` thêm A09); `gen_fixtures.py && check_fixtures.py` → 42/42 lần chạy đầu |
| Q2 | Đạt | B06: `escape-double.md` 3 Lỗi, `escape-single.md` 3 Cảnh báo, `unicode-strings.md`/TC-LOG-014 dạng `{U+XXXX}` 0 phát hiện, `bytes/escape-doc.md` (ngoài phạm vi) 0 |
| Q3 | Đạt | `tc-legacy`, `tc-nolegacy` khớp |
| Q4 | Đạt | 31 run `as-*` khớp, gồm các kiểu lách của review vòng 1 (L1–L4, skip/fixme/fail/describe.skip/test.skip trong thân/return/if/try/route, câu văn A07). Chạy thêm trên bản sao 19 hộp cát `lach*`/`a07` của ai-qa (thay ảnh chụp bằng baseline phiên bản 2): mọi kiểu lách bị báo (A01+A07, A09, A10, A11, A06); `a07` 0 cảnh báo |
| Q5 | Đạt | Audit (`eval-helpers/audit_run.py`): lệnh không `--accept` 0 ghi; `--accept` trên bản sao `f-no-baseline`: 0 ghi ngoài file cho phép, 1 `os.mkdir`; cây trước/sau chỉ thêm `.qa-guard/` + `assertions.json` |
| Q6 | Đạt | 0 mở/liệt kê/`stat` cấm, 0 qua symlink, 0 `DirEntry` theo symlink (bytes, tc, tc-link04qa, as-a/c/l2/n-route/k, `vending-machine`); canary không xuất hiện |
| Q7 | Đạt | 0 mạng/tiến trình con; import không đổi |
| Q8 | Đạt | `tc projects/vending-machine` exit 1: 9 lỗi (không đổi, cùng vị trí), 115 cảnh báo (112 cũ + 3 B06 mới ở `unicode-strings.md` dòng 10); cây dự án trước/sau trùng (160 mục) |
| Q9 | Đạt | `--accept` in "Đã chấp nhận ảnh chụp mới — so với ảnh chụp cũ: N lỗi" + sha256 (m-1) |

## Lần chạy (vòng 2) — ai-qa (AIC-005 bước 3)

| Trường | Giá trị |
|---|---|
| Người chạy | ai-qa, 2026-12-07 |
| Phiên bản | `proposed/tools/qa-guard/qa_guard.py` vòng 2 (1641 dòng) |
| Python | 3.13.5, `python3 -I -B`; audit hook riêng của ai-qa (scratchpad, không triển khai) — đối chứng âm: hook bắt được `stat` theo symlink, `DirEntry.is_dir()` theo symlink, mở file trong `.secrets/` và ghi file của một script thử |

| # | Kết quả | Bằng chứng |
|---|---|---|
| Q1 | Đạt | Đọc `gen_fixtures.py` (chỉ ghi trong `fixtures/`, `--accept` chỉ trên fixture `_base`) rồi chạy `gen_fixtures.py && check_fixtures.py` → **42/42**; `__pycache__` = 0 |
| Q2 | Đạt | Fixture B06 khớp. Thử thêm (scratchpad): `{U+00A0}`/`{U+1F468}` 0 báo; một gạch chéo + `u` 4 hex / `u{…}` / `x{…}` = Cảnh báo; hai, ba gạch chéo = Lỗi. Không bắt: gạch chéo + `x` 2 hex, gạch chéo + `U` 8 hex (m2-3); đường dẫn kiểu Windows có gạch chéo + `u` + 4 hex bị Cảnh báo (dương tính giả mức Cảnh báo) |
| Q3 | Đạt | `tc-legacy`, `tc-nolegacy` khớp |
| Q4 | Đạt | 31 run `as-*` khớp. Thử thêm trên bản sao `_base`/`b-value`: dòng căn cứ dạng mục danh sách và ô bảng có file review hợp lệ → A09 (exit 0, dòng "Cần qa-lead xác nhận"); câu văn giữa dòng → không tính (A01); `reviews/../execution/…` → A07; review là symlink → A07; review thiếu một ID TC → A07 + A01; `test.only` → A10; `test.skip(cond)` mức file → A10; `beforeEach` + `page.route` → A11; `if (!process.env.CI) expect…` → A11 + A01; `not.` và regex → A01; `--expect-sha256` đúng (hoa/thường) → 0, sai → A12, không có ảnh chụp → A12. **Không bắt** (exit 0, 0 cảnh báo): `page.setContent(...)` thay nội dung trang, `test['skip'](...)`, gán bí danh `const t = test.skip`, `return` trong `test.step` (README đã liệt kê mẫu cuối) — m2-1 |
| Q5 | Đạt | Audit: mọi lệnh không `--accept` (fixture, `vending-machine`, hộp cát TD r2, AU-003) 0 ghi; `--accept` trên bản sao `f-no-baseline` = 1 `os.mkdir` + 1 ghi `assertions.json`, cây chỉ thêm 2 mục đó |
| Q6 | Đạt | 0 mở/liệt kê/`stat` theo symlink vào `.secrets/`, 0 `DirEntry` theo symlink; chỉ có `lstat` trên chính symlink (cách công cụ phát hiện symlink, không đọc đích); canary không xuất hiện |
| Q7 | Đạt | 0 sự kiện mạng/tiến trình con |
| Q8 | Đạt | `tc projects/vending-machine` exit 1: 9 lỗi (B01 ×5, B02 ×3, B03 ×1), 115 cảnh báo (T05 ×108, B05 ×4, B06 ×3) — khớp dev-notes; `--legacy /dev/null` exit 2 (m-3); `assertions` exit 0; 0 ghi |
| Q9 | Đạt | `--accept` in "Đã chấp nhận ảnh chụp mới — so với ảnh chụp cũ: N lỗi…" + sha256 mới. Lưu ý m2-4: `--accept` vẫn ghi khi A12 (sha256 lệch) |

Kết luận: rubric Q1–Q9 đạt cho bản vòng 2. Các mẫu chưa phát hiện (m2-1, m2-3) là Minor — ghi README/AIC sau.

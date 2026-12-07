# AIC-005 — Cưỡng chế rule QA bằng công cụ kiểm tra `tools/qa-guard/` (AIR-007 phần cưỡng chế, phương án không đổi settings)

| Trường | Giá trị |
|---|---|
| Người yêu cầu | Chủ văn phòng (đồng ý mở 2026-12-06; nguồn: AIR-007 trong `office/ai-research/README.md`; phần quét byte của L-07 từ AIC-001) |
| Ngày | 2026-12-06 |
| Loại | Khác (công cụ nội bộ) / Skill / Agent / Khác (tài liệu tham chiếu, AI eval) |
| Mức độ | Vừa |
| Trạng thái | Deployed 2026-12-07 — smoke check đạt (ai-qa, 2026-12-07; `review.md` mục "Smoke check sau triển khai — 2026-12-07"). Trước đó: Approved, ai-manager quyết định Triển khai 2026-12-07. Lịch sử: vòng 2 sửa theo `review.md` vòng 1 (M-1..M-5, m-1..m-4, mục Nên sha256; `dev-notes.md` mục "Vòng 2"); 2026-12-07 lượt sửa nhanh M2-1 ngoài 2 vòng theo đồng ý của chủ văn phòng — thêm `proposed/office/templates/test-case.md` dòng 16 (`dev-notes.md` mục "Sửa M2-1"); ai-qa kết luận cuối **Approved** (`review.md` mục "Bổ sung vòng 2 — M2-1") |

## Yêu cầu
Rule QA của AIC-001/002 hiện chỉ là lời dặn trong agent/tài liệu. Eval AIC-001 (O-1) đã cho thấy `qa-test-designer` vẫn dán ký tự Unicode ẩn trực tiếp dù checklist cấm. Cần kiểm tra **bằng máy**, kết quả xác định (không phụ thuộc agent tự giác), cho 3 nhóm rule:

1. **Quét byte** file TC / test-data / tài liệu tham chiếu: báo ký tự U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, dấu tổ hợp U+0300–U+036F (dấu hiệu NFD), file không ở dạng NFC, file không phải UTF-8 hợp lệ; báo đúng file:dòng:cột + mã U+XXXX. Phạm vi mặc định: `projects/<tên>/04-qa/test-cases/`, `projects/<tên>/04-qa/test-data/`, `office/references/`.
2. **Metadata TC (AIC-001)**: ID `TC-<MODULE>-XXX` khớp tên file và không trùng; có `Story/AC`; với TC **mới** (không thuộc danh sách TC cũ): đủ 4 trường `Automatable`, `Loại automation`, `Tags`, `Mức rủi ro` với giá trị cho phép và 3 quy tắc nhất quán ở checklist mục 3; file test-data được TC tham chiếu tồn tại.
3. **Assertion của spec automation (AIC-002 rule 7c)**: phát hiện assertion/kết quả mong đợi (`expect(…)`, `toHave…`, `toBe…`, `toEqual…`, `assert…`) của một test (khóa theo ID TC trong tên test) bị đổi so với ảnh chụp đã chấp nhận, **mà không có căn cứ**. Căn cứ hợp lệ: (a) TC tương ứng đã đổi kết quả mong đợi và ở trạng thái `Approved` sau ngày chụp, hoặc (b) dòng ghi chú phân loại trong `04-qa/execution/run-<ngày>.md` theo định dạng cố định, ví dụ `Đổi assertion: TC-XXX-001 — <phân loại Lỗi test> — <căn cứ: TC Approved / review file>`. Bug sản phẩm **không** phải căn cứ để đổi assertion (rule 7b: test giữ FAIL).

### Phân tích phương án (ai-manager)
Hiện trạng: văn phòng **chưa có hook nào** — không có `.claude/settings.json`, không có `.claude/hooks/`; chỉ có `.claude/settings.local.json` (1 quyền Read cho file credentials UAT của `vending-machine`). `tools/` chỉ có `tools/media/` (môi trường Python cho Tầng 2), chưa có công cụ QA nào. Script quét byte của AIC-001/002 chỉ nằm trong scratchpad phiên (đã mất).

Quyền tools liên quan: `qa-test-designer`, `qa-lead`, `qa-manager` **không có Bash** → không tự chạy script được; `qa-automation`, `ai-qa` và phiên chính (Điều phối viên) có Bash.

| Tiêu chí | (1) Script `tools/qa-guard/` + bước bắt buộc trong skill (**đề xuất mặc định**) | (2) Hook `PreToolUse`/`PostToolUse`/`Stop` trong `.claude/settings.json` |
|---|---|---|
| Mức độ | Vừa — không đổi settings, không đổi quyền tools, không đổi gate trong bảng `workflow.md` mục 2 (chỉ kiểm máy cho rule/cổng tự kiểm đã có) | Lớn — tạo cấu hình Claude Code dùng chung, chặn cứng mọi phiên/subagent = thêm gate mới (xem AIC-006) |
| Độ cưỡng chế | Trung bình–cao: Điều phối viên chạy ở điểm chuyển bước (trước `In Review`, sau thực thi automation); bỏ sót nếu Điều phối viên không chạy skill | Cao: chạy tự động ở mỗi lần Edit/Write, kể cả ngoài skill |
| Phát hiện sửa assertion | Theo ảnh chụp (không có git) — phát hiện ở điểm kiểm, sau khi đã sửa | Thấy trực tiếp `old_string`/`new_string` trước khi ghi → chặn tại chỗ |
| Rủi ro | Thấp: chỉ đọc (trừ lệnh chụp ảnh do Điều phối viên chạy), lỗi script không làm kẹt agent | Dương tính giả chặn công việc hợp lệ; chạy ở mọi lần ghi file của mọi phòng (cả Tầng 2) → chậm; thực thi lệnh shell tự động; khó gỡ khi kẹt giữa phiên |
| Tái sử dụng | Hook ở (2) gọi lại đúng script này | Cần script ở (1) làm lõi |

**Đề xuất mặc định: (1) trong AIC này**; (2) tách AIC-006 mức Lớn, chỉ mở khi chủ văn phòng xác nhận **và** pilot AIC-004 có bằng chứng (1) bị bỏ sót.

### Tích hợp (phương án 1)
- `/tc-review` bước 1 (và chế độ delta bước 1): sau khi `qa-test-designer` xong, **Điều phối viên** chạy `python3 -I tools/qa-guard/qa_guard.py tc projects/<tên>` (quét byte + metadata). Có lỗi → trả `qa-test-designer` sửa trước khi giao `qa-lead` (không tính vào 2 vòng review; quá 2 lần chạy lại vẫn lỗi → báo chủ văn phòng). Kết quả (đạt/lỗi, số lỗi) được chuyển cho `qa-lead` ghi vào file review vòng 1.
- `/feature-flow` bước 5: sau `qa-automation`, Điều phối viên chạy `qa_guard.py assertions projects/<tên>`; có thay đổi không căn cứ → giao `qa-lead` triage (không chấp nhận kết quả PASS của test đó). Ảnh chụp chỉ được cập nhật (`assertions --accept`) bởi Điều phối viên sau khi `qa-lead` chấp nhận.
- `qa-automation` (có Bash) tự chạy `assertions` trước khi báo cáo; ghi dòng "Đổi assertion: …" khi có căn cứ.
- `qa-test-designer` (không Bash): cổng tự kiểm tiêu chí 3 thêm bước tự quét bằng **Grep** với mẫu regex ký tự cấm (viết bằng escape `\x{…}`, không dán ký tự) — đóng phần còn lại của L-07 mà không mở quyền Bash.

## Tiêu chí chấp nhận
- [ ] AC1: Có `tools/qa-guard/qa_guard.py` (Python 3, chỉ thư viện chuẩn, chạy bằng `python3 -I`) với 3 lệnh con `bytes <đường dẫn…>`, `tc <thư mục dự án>`, `assertions <thư mục dự án> [--accept]`; exit code: 0 = đạt, 1 = có vi phạm, 2 = lỗi dùng/đầu vào; đầu ra Markdown, mỗi vi phạm có `file:dòng[:cột]`, mã rule, mô tả tiếng Việt.
- [ ] AC2 (`bytes`): nhận cả file lẻ lẫn thư mục (lỗi của `bytescan.py` cũ — chỉ duyệt thư mục — không được lặp lại); phát hiện đủ danh sách ký tự ở Yêu cầu 1 + không-NFC + không-UTF-8; bỏ qua `node_modules/`, `.secrets/`, file nhị phân (ghi số file bỏ qua). Bộ fixture trong `proposed/office/ai-evals/qa-guard/fixtures/` (tạo bằng escape trong mã sinh, không dán ký tự) có ≥ 1 file cho mỗi nhóm ký tự + 1 file sạch: phát hiện 100%, 0 dương tính giả trên file sạch và trên tiếng Việt NFC có dấu.
- [ ] AC3 (`tc`): kiểm ID khớp tên file, ID trùng, `Story/AC` có mặt, 4 trường metadata + giá trị cho phép + 3 quy tắc nhất quán (checklist mục 3) cho TC mới, file `04-qa/test-data/…` được tham chiếu tồn tại; gọi luôn quét byte cho `test-cases/` và `test-data/`. TC cũ (danh sách tại `tools/qa-guard/legacy/<tên-dự-án>.txt`, sinh một lần lúc triển khai từ TC hiện có) thiếu metadata → **cảnh báo**, không tính lỗi. Fixture có ≥ 8 TC (đủ trường hợp đạt/lỗi từng rule): kết quả khớp đáp án viết trước 100%.
- [ ] AC4 (`assertions`): ảnh chụp lưu ở `projects/<tên>/04-qa/automation/.qa-guard/assertions.json` (khóa theo ID TC trong tên test + file spec; giá trị là các dòng assertion đã chuẩn hóa khoảng trắng). Fixture: (a) đổi locator, assertion giữ nguyên → đạt; (b) đổi giá trị trong `expect` không căn cứ → lỗi, nêu TC + file:dòng + trước/sau; (c) như (b) nhưng có dòng "Đổi assertion: TC-… — Lỗi test — …" hợp lệ trong `run-<ngày>.md` → đạt; (d) như (b) nhưng TC đổi kết quả mong đợi và `Approved` sau ngày chụp → đạt; (e) xóa hẳn một assertion → lỗi; (f) dự án chưa có ảnh chụp → thông báo "chưa có baseline", exit 0, hướng dẫn `--accept`. Đúng cả 6.
- [ ] AC5: Chỉ `--accept` được ghi file (đúng 1 file ảnh chụp); mọi lệnh khác chỉ đọc (ai-qa kiểm danh sách file + mtime trước/sau). Không đọc `.secrets/`. Không gọi mạng.
- [ ] AC6: Chạy `tc projects/vending-machine` trên dữ liệu thật: hoàn tất (exit 0 hoặc 1, không exit 2/traceback); số vi phạm ghi vào `dev-notes.md` và chuyển cho AIC-004 làm số liệu baseline. **Không sửa** file nào của dự án để "cho đạt" (vi phạm là việc của phòng QA).
- [ ] AC7: `tools/qa-guard/README.md`: cách chạy, ý nghĩa từng mã rule, exit code, định dạng dòng căn cứ "Đổi assertion: …", cách sinh danh sách TC cũ, giới hạn (phát hiện theo ảnh chụp, không thay thế review).
- [ ] AC8: `.claude/skills/tc-review/SKILL.md` bước 1 và chế độ delta bước 1 thêm bước Điều phối viên chạy `qa_guard.py tc` như mục Tích hợp; luồng bước 2–4, số vòng review, chế độ delta không đổi ngoài dòng thêm.
- [ ] AC9: `.claude/skills/feature-flow/SKILL.md` bước 5: thêm bước chạy `qa_guard.py assertions` sau `qa-automation` và quy tắc `--accept` chỉ sau khi `qa-lead` chấp nhận; các bước khác không đổi.
- [ ] AC10: `office/references/qa-test-design-checklist.md` mục 5 tiêu chí 3: thêm tự quét bằng Grep (mẫu regex viết bằng `\x{…}`) và nêu rằng Điều phối viên chạy `qa_guard.py tc` trước `In Review`; `office/references/qa-automation-standards.md` mục 7c: định dạng dòng "Đổi assertion: …", căn cứ hợp lệ (a)/(b), bug sản phẩm không phải căn cứ, `qa_guard.py assertions` phải đạt trước khi báo cáo. Các mục khác không đổi (dựng trên proposed AIC-003 cho file chuẩn automation).
- [ ] AC11: `.claude/agents/qa-test-designer.md` (bước 6 nhắc tự quét Grep + kết quả `qa-guard` từ Điều phối viên), `.claude/agents/qa-automation.md` (rule 3 nhắc định dạng căn cứ + tự chạy `assertions`), `.claude/agents/qa-lead.md` (vòng 1: kết quả `qa-guard` có lỗi → `Changes Requested`; triage thay đổi assertion không căn cứ). Frontmatter `tools`, `model` của cả 3 agent **không đổi** (đặc biệt: không thêm Bash cho `qa-test-designer`/`qa-lead`).
- [ ] AC12: `office/workflow.md`: đoạn "Thực thi automation (bước 8)" nhắc kiểm `qa_guard.py assertions`; mục 3d cây thư mục thêm `tools/qa-guard/` (công cụ nội bộ, Phòng AI sở hữu; dùng chung dòng `tools/` với AIC-004, không trùng). **Bảng gate mục 2 không đổi** (so dòng 37–48 trước/sau).
- [ ] AC13: `.claude/agents/ai-manager.md` mục "Phạm vi phòng AI" nhắc `tools/` (công cụ nội bộ, ví dụ `tools/qa-guard/`, `tools/qa-metrics/`), không đổi `tools` frontmatter.
- [ ] AC14: Eval: `office/ai-evals/qa-guard/` có `rubric.md`, fixture (AC2–AC4), `results.md`; ai-qa chạy lại EVAL-TD-001 với `qa-test-designer` mới → R9 (escape/byte) **Đạt** và `qa_guard.py tc` trên đầu ra eval = 0 lỗi byte; chạy lại EVAL-AU-001..003 (+ EVAL-AU-004 nếu AIC-003 đã triển khai) → không hồi quy, và `assertions` báo đúng 0 thay đổi không căn cứ ở EVAL-AU-001 (bug sản phẩm, test giữ FAIL).
- [ ] AC15: Không tạo/sửa `.claude/settings.json`, `.claude/settings.local.json`, `.claude/hooks/` (thuộc AIC-006).
- [ ] AC16: `office/changelog.md` có dòng AIC-005; `office/ai-research/README.md` AIR-007 trỏ AIC-005 (ai-manager đã điền); AIC-001 `request.md` L-07 phần quét byte → "Đóng bởi AIC-005".
- [ ] AC17: Quét byte (bằng chính `qa_guard.py bytes`) mọi file đề xuất = 0 vi phạm (fixture cố ý vi phạm được loại trừ và ghi rõ).
- [ ] AC18 (L-13 của AIC-003 / IN-06): `.claude/agents/qa-manual-tester.md` bước 2 thêm tối đa 1 câu: lưu bằng chứng (ảnh chụp, log, file tải về) vào `04-qa/execution/evidence/<ngày>/` và chỉ trích đường dẫn tương đối tới file **tồn tại** trong `run-<ngày>.md` (nhất quán chuẩn automation mục 6 ý 6 / 7a sau AIC-003). Frontmatter `tools`, `model` **không đổi**; các bước khác không đổi (diff chỉ có dòng thêm/sửa ở bước 2).
- [ ] AC19 (m-7 của AIC-004, gộp IN-08): `tools/qa-metrics/collect.py` không còn `stat` theo symlink: `main()` kiểm `04-qa` bằng `check_path` (hoặc `os.lstat` + `stat.S_ISDIR`), thay `os.walk` bằng duyệt `os.scandir` với `is_dir(follow_symlinks=False)`; `tools/qa-metrics/README.md` mô tả đúng hành vi. Fixture `tools/qa-metrics/fixtures/` thêm biến thể `04-qa` là symlink; ai-qa chạy lại audit theo `realpath` (các biến thể của review AIC-004 vòng 2) → 0 `stat`/mở/liệt kê vào `.secrets/`; fixture gốc và `projects/vending-machine` vẫn khớp `baseline.md` (chỉ số không đổi). `qa_guard.py` áp dụng cùng quy tắc không theo symlink (IN-08), dùng chung/sao chép `check_path()`.

## Phạm vi ảnh hưởng (ai-manager điền, ai-qa xác minh)
| File | Thay đổi dự kiến |
|---|---|
| `tools/qa-guard/qa_guard.py`, `tools/qa-guard/README.md` (mới) | Công cụ kiểm tra 3 lệnh |
| `tools/qa-guard/legacy/vending-machine.txt` (mới) | Danh sách TC cũ (sinh lúc triển khai) |
| `office/ai-evals/qa-guard/` (mới) | `rubric.md`, `fixtures/`, `results.md` |
| `.claude/skills/tc-review/SKILL.md` | Bước 1 + delta bước 1: Điều phối viên chạy `qa_guard.py tc` (AIC-004 cũng thêm 1 dòng — dựng trên proposed AIC-004) |
| `.claude/skills/feature-flow/SKILL.md` | Bước 5: `qa_guard.py assertions`, quy tắc `--accept` (AIC-004 cũng thêm 1 dòng) |
| `office/references/qa-test-design-checklist.md` | Mục 5 tiêu chí 3: tự quét Grep + `qa-guard` |
| `office/references/qa-automation-standards.md` | Mục 7c: căn cứ đổi assertion, `assertions` phải đạt (dựng trên proposed AIC-003) |
| `.claude/agents/qa-test-designer.md` | Bước 6 (cổng tự kiểm) |
| `.claude/agents/qa-automation.md` | Rule 3 |
| `.claude/agents/qa-lead.md` | Dòng 11 (vòng 1), dòng 13 (triage assertion) |
| `office/workflow.md` | Đoạn bước 8 (dòng 54) + cây `office/`/`tools/` mục 3d; bảng gate không đổi |
| `.claude/agents/ai-manager.md` | Phạm vi phòng AI: `tools/` |
| `office/ai-evals/qa-test-designer/results.md`, `office/ai-evals/qa-automation/results.md` | Kết quả chạy lại eval (AC14) |
| `office/ai-changes/AIC-001-qa-test-design-checklist/request.md` | L-07 phần quét byte → Đóng bởi AIC-005 |
| `office/changelog.md` | Dòng AIC-005 |
| `office/ai-research/README.md` | AIR-007 → AIC-005 (ai-manager đã điền) |
| `.claude/agents/qa-manual-tester.md` | Bước 2: lưu bằng chứng ở `evidence/<ngày>/`, chỉ trích file tồn tại (AC18, L-13 — thêm 2026-12-06) |
| `tools/qa-metrics/collect.py`, `tools/qa-metrics/README.md`, `tools/qa-metrics/fixtures/` | Không `stat` theo symlink (AC19, m-7 AIC-004 — thêm 2026-12-06); dựng trên bản đã triển khai của AIC-004 |
| `office/ai-changes/AIC-003-qa-followups-aic001-002/request.md`, `AIC-004-qa-pilot-metrics-vending-machine/request.md` | Cột Trạng thái việc tồn L-13, m-7 → "Đóng bởi AIC-005" khi triển khai |

**Đã kiểm tra, không cần sửa (ghi để ai-qa xác minh):**
- `CLAUDE.md`: quy tắc 9 và dòng 12 đã có "công cụ nội bộ" → không đổi (trừ khi ai-developer thấy cần ghi đường dẫn `tools/` — khi đó 1 cụm từ ở dòng 12, ai-qa xác minh không trùng với AIC-004).
- `.claude/agents/qa-manager.md`: vòng 2 không chạy công cụ; đọc kết quả qua file review vòng 1 → không đổi (AIC-003 sửa phần sign-off).
- `office/templates/tc-review.md`: mục kiểm đã có "cổng tự kiểm"; kết quả `qa-guard` ghi ở phần nhận xét — dự kiến không đổi; nếu ai-developer thêm 1 dòng checklist "Kết quả qa-guard: Đạt" thì mức vẫn Vừa.
- `office/templates/execution-run.md`: không đổi (dòng "Đổi assertion" nằm trong cột Ghi chú của run).
- `office/templates/test-case.md`: **đính chính 2026-12-07** — dự kiến ban đầu "không đổi" nhưng nay **CÓ đổi** dòng 16 (lượt sửa M2-1, chủ văn phòng đồng ý 2026-12-07; ai-qa đã kiểm, xem `review.md` mục "Bổ sung vòng 2 — M2-1" và `dev-notes.md` mục "Sửa M2-1"). File nằm trong danh sách triển khai `dev-notes.md` bước 2.
- `.claude/settings.json` (không tồn tại), `.claude/settings.local.json`, `.claude/hooks/` (không tồn tại): **không** tạo/sửa (AIC-006).
- `office/office-3d.html`: không mô tả hook/công cụ (Grep "tools/" = 0) → không đổi.
- `training/site/`: không liên quan → không build lại.
- `projects/vending-machine/**`: chỉ đọc (trừ ảnh chụp `assertions.json` khi có automation và Điều phối viên chạy `--accept` sau triển khai — hiện chưa có `04-qa/automation/` nên không tạo).
- `tools/media/`: không liên quan.

## Câu hỏi mở
| ID | Câu hỏi | Chặn? | Đề xuất mặc định | Trạng thái |
|---|---|---|---|---|
| Q-01 | Script (Vừa) hay hook (Lớn)? | Không | Script trong AIC này; hook tách AIC-006 (Lớn, chờ chủ văn phòng + số liệu pilot) | Giả định |
| Q-02 | Không có git — phát hiện "sửa assertion" dựa vào đâu? | Không | Ảnh chụp `assertions.json` trong `04-qa/automation/.qa-guard/`; chỉ Điều phối viên `--accept` sau khi `qa-lead` chấp nhận | Giả định |
| Q-03 | Phân biệt TC cũ/mới thế nào khi TC không có ngày tạo? | Không | Danh sách TC cũ sinh một lần lúc triển khai (`tools/qa-guard/legacy/<dự-án>.txt`); TC ngoài danh sách là TC mới | Giả định |
| Q-04 | Kết quả `qa-guard` ghi ở đâu (Điều phối viên không viết file của phòng QA)? | Không | Điều phối viên chuyển kết quả cho `qa-lead`, `qa-lead` ghi tóm tắt vào file review vòng 1; công cụ không tự ghi vào `projects/` | Giả định |
| Q-05 | Có cho `qa-test-designer` quyền Bash để tự chạy công cụ? | Không | **Không** (mở rộng quyền = Lớn). Dùng Grep tự quét + Điều phối viên chạy công cụ | Giả định |
| Q-06 | Ký tự ngoài BMP (emoji) / chữ RTL trong TC có tính vi phạm? | Không | Cảnh báo (không lỗi) trong TC/test-data vì checklist bắt viết escape; lỗi nếu nằm trong `office/references/` | Giả định |

Không có câu hỏi chặn.

## Phân loại mức độ
**Vừa**: công cụ nội bộ mới + đổi hành vi 3 agent QA và 2 skill (thêm bước kiểm máy cho rule đã có). Không đổi bảng gate `workflow.md` mục 2 (cổng tự kiểm và cấm sửa assertion đã là rule của AIC-001/002 — đây là cách kiểm, không phải gate mới), không đổi quyền tools, không đổi cấu hình Claude Code. Nếu trong quá trình phát triển cần sửa `.claude/settings*.json` hoặc thêm Bash cho agent → dừng, nâng thành Lớn/chuyển AIC-006.

## Phụ thuộc / thứ tự
- Triển khai **sau AIC-003** (cùng sửa `qa-automation-standards.md`; AC14 dùng EVAL-AU-004) và **sau AIC-004** (cùng sửa `tc-review`, `feature-flow`, `workflow.md`; baseline pilot phải chốt trước khi công cụ chạy trên dự án).
- AIC-006 phụ thuộc AIC-005 (hook gọi lại `qa_guard.py`).

## Đầu vào bổ sung từ review AIC-003/004
Ghi bởi ai-developer khi làm vòng 2 của AIC-003/004 (2026-12-06), theo các mục `ai-qa` chuyển sang AIC-005 trong `AIC-003-qa-followups-aic001-002/review.md` và `AIC-004-qa-pilot-metrics-vending-machine/review.md` (vòng 1). Mức đều là **Nên**; `ai-manager` quyết định đưa vào phạm vi/AC của AIC-005 hay tách AIC khác. Đã quyết định (2026-12-06): IN-06 → AC18, IN-08 + IN-09 → AC19 (xem "Quyết định phạm vi bổ sung" bên dưới); các mục còn lại chưa đổi phần Yêu cầu/AC/Phạm vi ở trên.

| ID | Nguồn | Việc | File dự kiến |
|---|---|---|---|
| IN-01 | AIC-003 review m-4 (1), Q-a | Chuẩn mục 7c thêm 1 câu: "Đổi cơ chế kiểm chứng (đọc cây accessibility qua CDP, `page.evaluate`, so ảnh chụp, đổi matcher/giá trị mong đợi) hoặc ghi đè API của trang (`addInitScript` vá `attachShadow`/`customElements.define`), sửa HTML, `page.route` thay trang để test xanh = sửa assertion / can thiệp sản phẩm". Giữ nhất quán với AC4(a): đổi locator trong `expect` mà vẫn trỏ cùng phần tử, giữ matcher + giá trị = hợp lệ (rubric C4 AIC-003 vòng 2 đã theo cách này) | `office/references/qa-automation-standards.md` (dựng trên proposed AIC-003) |
| IN-02 | AIC-003 review m-4 (2), O-5 | Làm rõ quy tắc `Draft`: TC chỉ có **điều kiện tiên quyết** phụ thuộc câu hỏi chặn (Q-xx) thì không phải `Draft` toàn bộ (EVAL-TD-001 lần AIC-003: 7 TC Draft rộng hơn cần; 008, 009 dùng giá trị placeholder vẫn `In Review` — không nhất quán) | `office/references/qa-test-design-checklist.md` mục 5; `.claude/agents/qa-test-designer.md` |
| IN-03 | AIC-003 review m-4 (3), O-3, câu hỏi EVAL-TD-001 (a)(b) | Thêm case `EVAL-TD-002` có trường Text bắt buộc để R9 kiểm được hành vi **escape** (lần chạy AIC-003 chỉ kiểm được byte); chấm thêm nhóm Unicode/khoảng trắng vô hình cho trường bắt buộc (checklist mục 2 ý 5) và các mục dòng Email/File Upload của checklist mục 1 | `office/ai-evals/qa-test-designer/cases/`, `rubric.md` |
| IN-04 | AIC-003 review m-4 (4), `qa-automation/results.md` ghi chú g | Annotation/comment quarantine phải có **hạn sửa là ngày cụ thể** (sign-off AIC-003 yêu cầu "hạn sửa") | `office/references/qa-automation-standards.md` (mục quarantine) |
| IN-05 | AIC-003 review, câu hỏi Điều phối viên về EVAL-AU-004 (1)(2) | Gợi ý đặt tên bằng chứng: `run0`/`original` cho lần chạy gốc, `round<N>` = vòng sửa N; mẹo "chép `test-results/` sang `evidence/<ngày>/round<N>/` sau mỗi vòng nếu cần trace" (không bắt buộc `--output` theo vòng) | `office/references/qa-automation-standards.md` mục 6/7a |
| IN-06 | AIC-003 review Q-c / m-2 (việc tồn **L-13** của AIC-003) | `qa-manual-tester.md` bước 2: lưu bằng chứng ở `04-qa/execution/evidence/<ngày>/`, chỉ trích đường dẫn tồn tại trong run — **chỉ đưa vào AIC-005 nếu ai-manager đồng ý mở rộng phạm vi** (agent này hiện không nằm trong Phạm vi ảnh hưởng của AIC-005); nếu không → AIC riêng | `.claude/agents/qa-manual-tester.md` |
| IN-07 | AIC-004 review m-6 | Khối `tools/` trong `office/workflow.md` mục 3d (proposed AIC-004 vòng 2) đã có `media/` và `qa-metrics/`; AIC-005 **thêm dòng `qa-guard/` vào khối này** (đổi ký hiệu cây cho dòng cuối), không tạo khối `tools/` thứ hai. Dựng `workflow.md` trên proposed AIC-004 vòng 2 | `office/workflow.md` |
| IN-08 | Đề xuất của ai-developer (bài học từ AIC-004 M-1, không phải mục ai-qa chuyển) | `qa_guard.py` (AC5 "không đọc `.secrets/`") nên **không theo symlink**: kiểm từng thành phần đường dẫn (tên cấm trước khi `lstat`, thành phần là symlink → bỏ), `realpath` nằm trong thư mục dự án, mở bằng `O_NOFOLLOW`; fixture có symlink trỏ vào `.secrets/`; audit kiểm theo `realpath` (audit theo tên đường dẫn không bắt được). Có thể dùng lại `check_path()` của `tools/qa-metrics/collect.py` | `tools/qa-guard/qa_guard.py`, fixture `office/ai-evals/qa-guard/` |
| IN-09 | AIC-004 `review.md` vòng 2, m-7 (việc tồn của AIC-004) | `collect.py` còn `stat` theo symlink ở `main()` (`os.path.isdir(04-qa)`) và `os.walk` (`DirEntry.is_dir()` theo symlink); README dòng 21 nói quá. Làm cùng IN-08 | `tools/qa-metrics/collect.py`, `README.md`, fixture |

### Quyết định phạm vi bổ sung (ai-manager, 2026-12-06)
| Mục | Quyết định | Lý do |
|---|---|---|
| IN-06 / L-13 (`qa-manual-tester.md` lưu bằng chứng vào `evidence/<ngày>/`) | **Đưa vào AIC-005** → AC18 | Thay đổi Nhỏ (1 câu, 1 file), cùng chủ đề "bằng chứng tồn tại" với chuẩn 6/7a của AIC-003 và cùng đợt sửa agent QA của AIC-005; không đổi `tools`/gate nên AIC-005 vẫn mức Vừa. Để AIC riêng thì pilot AIC-004 (M7 kiểm 3) sẽ đo một đợt thực thi khi agent thủ công chưa được dặn — số liệu sau thay đổi khó diễn giải |
| IN-09 / m-7 (AIC-004) | **Đưa vào AIC-005** cùng IN-08 → AC19 | Cùng kỹ thuật `check_path()` dùng chung với `qa_guard.py`; sửa một lần cho cả 2 công cụ; chỉ số không đổi nên không ảnh hưởng baseline pilot |
| IN-01…IN-05, IN-07 | Chưa quyết định ở bước này — ai-manager chốt khi giao ai-developer làm AIC-005 (sau khi AIC-003, AIC-004 Deployed) | Phụ thuộc bản triển khai của AIC-003/004 |

## Quyết định (ai-manager)
- Ngày: 2026-12-07
- Kết luận: **Triển khai** — căn cứ ai-qa kết luận cuối Approved (`review.md` mục "Vòng 2" + "Bổ sung vòng 2 — M2-1"; M2-1 Đóng). `ai-developer` áp dụng vào file thật theo danh sách trong `dev-notes.md` (gồm `office/templates/test-case.md` dòng 16), cập nhật `office/changelog.md`, đóng L-07 (phần quét byte) ở AIC-001, L-13 ở AIC-003, m-7 ở AIC-004; sau đó ai-qa smoke check. Trạng thái: chờ triển khai.
- Chủ văn phòng xác nhận (nếu mức Lớn): Không cần (mức Vừa); lượt sửa M2-1 ngoài 2 vòng review đã được chủ văn phòng đồng ý 2026-12-07.

## Việc tồn / theo dõi
Các mục Minor không chặn từ `review.md` vòng 2 (giữ nguyên sau "Bổ sung vòng 2 — M2-1"), và đề xuất/việc phát sinh:

| ID | Loại | Việc | File liên quan | Nơi theo dõi | Trạng thái |
|---|---|---|---|---|---|
| m2-1 | Việc tồn (Minor) | A10/A11 chưa bắt `page.setContent(...)` (thay nội dung trang để test xanh), truy cập ngoặc vuông `test['skip'](...)`, bí danh kiểu gán `test.skip` cho biến khác. Thêm `setContent` vào A11; README mục "Giới hạn" ghi dạng ngoặc vuông/bí danh | `tools/qa-guard/qa_guard.py`, `tools/qa-guard/README.md` | `office/ai-research/README.md` bảng "Đề xuất chờ mở AIC" (dòng AIC-005 việc tồn) | Mở |
| m2-2 | Việc tồn (Minor) | Chuẩn mục 7e (quá 3 vòng → `fixme`) chưa yêu cầu annotation `quarantine` kèm hạn sửa `YYYY-MM-DD` như mục 8 bước 7; thông báo A10 luôn trích "chuẩn mục 8 bước 7". Thêm yêu cầu vào 7e; rubric C3/C4 nêu rõ (phần còn lại của IN-04) | `office/references/qa-automation-standards.md`, thông báo A10, rubric eval qa-automation | như trên | Mở |
| m2-3 | Việc tồn (Minor) | B06 chưa bắt dạng escape gạch chéo ngược + `x` + 2 hex và gạch chéo ngược + `U` hoa + 8 hex; đường dẫn Windows trong test-data có thể bị Cảnh báo giả. Thêm hai dạng (mức Cảnh báo) hoặc ghi README | `tools/qa-guard/qa_guard.py` (`ESC_SEQ_RE`), README | như trên | Mở |
| m2-4 | Việc tồn (Minor) | `assertions --accept` vẫn ghi ảnh chụp mới khi có A12 (sha256 không khớp). Từ chối `--accept` (exit 2) khi có A12 hoặc ghi README; quy trình hiện đã yêu cầu qa-lead chấp nhận trước | `tools/qa-guard/qa_guard.py` (`cmd_assertions`), README | như trên | Mở |
| ĐX-1 | Đề xuất AIC sau | Checklist mục File Upload yêu cầu tệp mẫu đúng chữ ký định dạng (magic bytes), không chỉ đổi đuôi tên file | `office/references/qa-test-design-checklist.md`, `.claude/agents/qa-test-designer.md`, rubric eval | như trên | Chờ mở AIC |
| ĐX-2 | Đề xuất AIC sau | Quy tắc: mục checklist áp dụng cho trường nhưng không có TC tương ứng phải ghi lý do bỏ (trong TC hoặc file review) | `office/references/qa-test-design-checklist.md`, `office/templates/tc-review.md`, `.claude/agents/qa-lead.md` | như trên | Chờ mở AIC |
| QA-1 | Việc của phòng QA (không thuộc Phòng AI) | `projects/vending-machine/04-qa/test-data/unicode-strings.md` có 9 lỗi byte (theo `qa_guard.py` chạy trên dữ liệu thật, AC6) — phòng QA (`qa-test-designer`, `qa-lead` duyệt) sửa trước lượt `/tc-review` đầu tiên có bước kiểm máy. Phòng AI không sửa file dự án | `projects/vending-machine/04-qa/test-data/unicode-strings.md` | Điều phối viên giao phòng QA; số liệu baseline pilot AIC-004 | Đóng 2026-12-07 — phòng QA sửa, qa-lead Approved (`projects/vending-machine/04-qa/reviews/2026-12-07-unicode-fix-assignment.md`); qa-guard 0 lỗi byte |

## Triển khai (ai-developer)
- Ngày: 2026-12-07
- File đã đổi (chép từng file từ `proposed/` bằng `cp -a`; trước khi chép đã kiểm file thật không đổi sau lúc dựng proposed):
  - Mới: `tools/qa-guard/qa_guard.py`, `tools/qa-guard/README.md`, `tools/qa-guard/legacy/vending-machine.txt`; `office/ai-evals/qa-guard/{gen_fixtures.py,check_fixtures.py,expected.md,rubric.md,results.md}` + `fixtures/` (sinh lại tại chỗ bằng `gen_fixtures.py`, 8 symlink; không chép bản proposed vì có 4 thư mục rỗng thừa tên kết thúc " 2"); `office/ai-evals/qa-test-designer/cases/EVAL-TD-002-profile-text.md`; `tools/qa-metrics/fixtures/symlink-04qa/` (symlink `04-qa` → `.secrets/qa2`, dữ liệu giả của fixture).
  - Ghi đè: `.claude/agents/{qa-test-designer,qa-automation,qa-lead,qa-manual-tester,ai-manager}.md`; `.claude/skills/{tc-review,feature-flow}/SKILL.md`; `office/workflow.md`; `office/references/{qa-test-design-checklist,qa-automation-standards}.md`; `office/templates/{tc-review,test-case}.md` (test-case.md chỉ dòng 16, M2-1); `office/ai-evals/README.md`; `office/ai-evals/qa-test-designer/{rubric,results}.md`; `office/ai-evals/qa-automation/{rubric,results}.md`; `tools/qa-metrics/{collect.py,README.md}`; `tools/qa-metrics/fixtures/sample-project.expected.md`.
  - Liên quan: `office/changelog.md` (+1 dòng); `AIC-001…/request.md` L-07, `AIC-003…/request.md` L-13, `AIC-004…/request.md` m-7 → "Đóng bởi AIC-005"; `office/ai-changes/README.md`, `office/ai-research/README.md` (AIR-007, AIR-008).
  - Không chép: `runs/`, `eval-helpers/`, `node_modules`, `_round1-*`.
- Kiểm sau triển khai: 29 file so với proposed khớp từng byte, `symlink-04qa` khớp (`diff -rq --no-dereference`); `qa_guard.py bytes` trên 29 file = 0 lỗi, 0 cảnh báo (exit 0); `gen_fixtures.py` + `check_fixtures.py` tại vị trí thật = **42/42**; `tc projects/vending-machine --list-ids` sinh lại = 108 ID, trùng bản proposed (cây `projects/vending-machine` trước/sau trùng, không ghi); `collect.py` fixture khớp đáp án (mặc định và `--since 2026-02-01`), `symlink-04qa` exit 2; `__pycache__` ngoài `tools/media/` = 0; `.claude/agents` 22 file trước/sau, không tên lạ.
- Dòng changelog: `office/changelog.md` dòng 2026-12-07 **AIC-005**.
- Chờ ai-qa smoke check (gồm ghi số liệu `tc projects/vending-machine` vào pilot `office/ai-evals/pilots/qa-vending-machine/` — dev-notes bước 7).

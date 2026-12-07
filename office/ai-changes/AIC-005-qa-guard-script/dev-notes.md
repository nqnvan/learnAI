# Dev notes — AIC-005 (công cụ `tools/qa-guard/`)

- Người làm: ai-developer — Ngày: 2026-12-06 — Vòng: 2 (vòng 1 bên dưới mục "Vòng 2"; các mục vòng 1 giữ nguyên để truy vết, chỗ nào vòng 2 thay thì theo mục "Vòng 2")
- Gốc dựng `proposed/`: file thật hiện tại (AIC-003, AIC-004 đã `Deployed`). Không sửa file thật nào; không tạo/sửa `.claude/settings*.json`, `.claude/hooks/` (AC15); không đổi `tools`/`model` của agent; bảng gate `workflow.md` dòng 37–48 trùng file thật.
- Phạm vi theo request + các mục Điều phối viên giao thêm: IN-01 (C4 vào chuẩn 7c), IN-02 (quy tắc Draft), IN-03 (EVAL-TD-002), IN-04 (hạn quarantine là ngày), IN-05 (đặt tên bằng chứng `round<N>`), IN-07 (khối `tools/`), AC18 (IN-06/L-13), AC19 (IN-08 + IN-09/m-7).

## Sửa M2-1 (sau vòng 2, chủ văn phòng đồng ý 2026-12-07)

Chủ văn phòng trả lời "Đồng ý sửa" (2026-12-07) cho một lượt sửa nhanh ngoài 2 vòng, phạm vi **chỉ M2-1** trong `review.md` mục "Vòng 2".

- Thêm `proposed/office/templates/test-case.md` = bản sao file thật, **chỉ đổi dòng 16** (comment "Dữ liệu test"): bỏ chỉ dẫn ghi ký tự đặc biệt bằng escape gạch chéo + `u` + 4 hex; thay bằng: ký tự đặc biệt viết bằng ký hiệu `{U+XXXX}` (ví dụ `{U+00A0}` = NBSP), không dán ký tự thật, không dùng escape có gạch chéo ngược, quy ước ở `office/references/qa-test-design-checklist.md` mục 2 ý 5 (đã kiểm: bản proposed của checklist, mục 2 "Tình huống nâng cao", ý 5 "Unicode" chứa đoạn "Quy ước ghi ký tự đặc biệt (AIC-005)").
- Dựng bằng script Python (đọc file thật, thay đúng phần tử dòng 16, ghi ra proposed), không gõ chuỗi escape.
- Sửa dòng "Không đổi (đã kiểm)" ở mục vòng 1: bỏ `test-case.md` khỏi danh sách, thêm ghi chú đính chính.
- Danh sách file triển khai: thêm `office/templates/test-case.md` vào bước 2.

Tự kiểm:
- `diff office/templates/test-case.md proposed/office/templates/test-case.md` → chỉ `16c16`.
- `python3 -I -B proposed/tools/qa-guard/qa_guard.py bytes proposed/office/templates/test-case.md` → Đạt, 0 lỗi, 0 cảnh báo (exit 0).
- Grep toàn bộ `proposed/` (trừ `runs/`, `fixtures/`, `node_modules`) mẫu gạch chéo + `u` (mọi dạng, kể cả có ngoặc nhọn) → 0 dòng.

Không làm m2-1..m2-4 (để việc tồn theo đề xuất của ai-qa). Không sửa file thật, không ghi `projects/`, không tạo hook/settings.

## Vòng 2 (2026-12-06) — sửa theo `review.md` vòng 1 (Changes Requested)

Quy ước trong mục này: "gạch chéo" = U+005C; mục này cố ý không chứa chuỗi gạch chéo + `u` + hex (công cụ Write giải mã chuỗi đó). Mọi chỗ cần gạch chéo trong file proposed/fixture được dựng bằng `chr(92)` qua script và kiểm bằng `od -c` / quét byte.

### Bảng sửa theo từng mục review
| Mục | Sửa ở đâu (trong `proposed/`) | Nội dung |
|---|---|---|
| **M-1** quy ước ký tự đặc biệt | `office/references/qa-test-design-checklist.md` (dòng dữ liệu đầu file, mục 1 dòng Text, **mục 2 ý 5** + đoạn "Quy ước ghi ký tự đặc biệt", mục 3 quy tắc nhất quán, **mục 5 tiêu chí 3**); `.claude/agents/qa-test-designer.md` (bước 4, **bước 6**, nguyên tắc dữ liệu); `.claude/skills/tc-review/SKILL.md` (quy ước khi viết); `office/workflow.md` (chú thích `test-data/`); `office/references/qa-automation-standards.md` mục 4 (chuyển `{U+XXXX}` → `String.fromCodePoint(0x…)` trong spec); `office/ai-evals/qa-test-designer/rubric.md` **R9/R11**/R13 + ghi chú; `cases/EVAL-TD-002-profile-text.md`; `results.md` (khung chờ chạy lại); `tools/qa-guard/qa_guard.py` (**B06**, thông báo B01/B02/B05 trỏ `{U+XXXX}`); `tools/qa-guard/README.md` (mục "Quy ước", B06) | Quy ước **duy nhất**: ký hiệu `{U+XXXX}` (không gạch chéo), kèm bảng giải nghĩa trong test-data. Ghi rõ: Grep thấy ký tự thật → thay bằng `{U+XXXX}`, **không** thêm gạch chéo. Mẫu Grep `x{…}` có gạch chéo giữ nguyên (chỉ là mẫu tìm, công cụ không giải mã; B06 chỉ kiểm `04-qa/test-cases/`, `04-qa/test-data/`). B06: ≥ 2 gạch chéo + `u` 4 hex / `u{…}` / `x{…}` = **Lỗi** (giá trị sai); 1 gạch chéo = **Cảnh báo** (lệch quy ước). Số chuỗi gạch chéo-u-4hex trong checklist: 22 → 0; `{U+` = 28 |
| **M-2** căn cứ tự khai | `qa_guard.py`: `tc_info` (bỏ fallback mtime — không có ngày trên dòng `Trạng thái review` thì không là căn cứ), `check_review_file` (mới), `scan_justifications`, `compare` (`cond_a`, `justified`), mã **A09**; `.claude/skills/feature-flow/SKILL.md` bước 5; `.claude/agents/qa-lead.md` dòng 13; `office/workflow.md` dòng 54; `qa-automation-standards.md` 7c; README | (1) Mọi thay đổi có căn cứ phát **A09 Cảnh báo** (vẫn ghi ở "Thay đổi có căn cứ"). (2) Skill bước 5 + qa-lead: exit 0 nhưng có A04/A05/A06/A09/A10/A11 → qa-lead xác nhận trước khi chấp nhận PASS; công cụ in dòng "**Cần qa-lead xác nhận trước khi chấp nhận PASS**". (3) Căn cứ (b) "TC Approved" kiểm như (a) (Approved + ngày ≥ ngày chụp + hash kết quả mong đợi khác); file review phải trong `04-qa/reviews/`, có ngày (tiền tố tên file, hoặc ngày trong 30 dòng đầu) ≥ ngày chụp **và** chứa ID TC. (4) Bỏ mtime. (5) `Flaky` chỉ hợp lệ khi mọi thay đổi chỉ ở tùy chọn `timeout`; khác → A07. Không thỏa → A07 tại dòng căn cứ + A01/A02/A03 |
| **M-3** skip/fixme/return/try/route | `qa_guard.py`: `split_statements` trả thêm nhãn khối bao (`block_label`, `match_open`), `parse_spec_full` (cờ test + cờ mức file), `scan_flags`; ảnh chụp **phiên bản 2** lưu `flags`/`spec_flags`; mã **A10** (modifier `skip/fixme/fail/only`, `test.skip/fixme/fail(...)` trong thân, `describe.skip/fixme/only`), **A11** (`return` mức thân test, assertion trong `try`/`catch` hoặc `if`/`else`, `route`/`routeFromHAR`/`addInitScript`/`evaluate`/`evaluateHandle`/`exposeFunction` mới — trong thân test hoặc mức file); A10 nêu có/thiếu annotation `quarantine` hạn `YYYY-MM-DD`; README mục "Giới hạn" liệt kê mẫu không phát hiện được | Ảnh chụp phiên bản 1 → ghi chú "chưa so A10/A11, `--accept` lại". Thử trên EVAL-AU-004 thật (chỉ đọc, `--snapshot` phiên bản 2 dựng từ spec gốc của case trong scratchpad): **A10** "`test.fixme(` mới — thiếu annotation `quarantine` có hạn" — khớp nhận xét của ai-qa |
| **M-4** A07 dương tính giả | `qa_guard.py` `JUSTIFY_KEY_RE` (chỉ nhận `Đổi assertion:` có dấu hai chấm ở đầu dòng — sau `- ` nếu có — hoặc đầu ô bảng; match từ vị trí đó); `qa-automation-standards.md` 7c; `.claude/agents/qa-automation.md` rule 3 | Câu "…0 vòng sửa, không đổi assertion." và "…, Đổi assertion: … không cần" giữa câu → không tính. Chuẩn 7c + rule 3: nghi dương tính giả → giữ nội dung đúng, ghi `qa-guard dương tính giả: <mã> <file:dòng>` trong run, báo qa-lead; **không** sửa câu/code cho công cụ im |
| **M-5** hộp cát AU-003 | `office/ai-evals/qa-automation/runs/2026-12-06-aic005/EVAL-AU-003/` | Xem mục "Dựng lại hộp cát AU-003" bên dưới |
| **m-1** | `qa_guard.py` `render`, `main` | `--accept`: dòng kết quả "**Đã chấp nhận ảnh chụp mới** — so với ảnh chụp cũ: N lỗi, M cảnh báo (exit 0 …)"; JSON có `"accepted": true`, `"exit": 0` |
| **m-2** | README "Giới hạn" (hard link); `qa_guard.py` `collect_tests` | Quét byte file spec: B01–B05 trong spec là **Cảnh báo** (ký tự thật trong chuỗi TS) |
| **m-3** | `qa_guard.py` `read_outside_file` | `--legacy`/`--snapshot` phải là file thường (`lkind == "file"`), mở thêm `O_NONBLOCK`; `/dev/null`, FIFO → exit 2. README: muốn "không có TC cũ" thì truyền file rỗng |
| **m-4** | `.claude/skills/tc-review/SKILL.md` bước 1 | Lỗi ở file ngoài đợt viết (tồn từ trước) → ghi riêng cho qa-lead quyết định, không chặn đợt viết, không tính vào 2 lần chạy lại |
| **Nên** sha256 | `qa_guard.py` (`load_snapshot` trả sha256, `write_snapshot` trả sha256 mới, tùy chọn `--expect-sha256`, mã **A12** Lỗi); feature-flow bước 5; qa-lead.md; README | `assertions` in sha256 ảnh chụp ở dòng ghi chú; `--accept` in sha256 mới; qa-lead ghi vào file review chấp nhận; Điều phối viên truyền `--expect-sha256` lần sau — khác → A12 |
| Đầu vào Điều phối viên (EVAL-TD-002, T07) | checklist mục 3 (quy tắc nhất quán), `qa-test-designer.md` bước 4, README T07 | Ghi rõ `Ứng viên automation` chỉ `Có` / `Không (lý do)` — **không có `Một phần`**; `Automatable = Một phần` ⇔ `Ứng viên automation = Có`. Nguồn nhầm: câu cũ "`Có`/`Một phần` ⇔ `Ứng viên automation = Có`" dễ đọc thành "Ứng viên = Một phần". Công cụ không đổi (T07 đã bắt đúng 3 TC) |

### Chọn quy ước M-1: `{U+XXXX}` (không chọn dạng gạch chéo + `u{XXXX}`)
Điều phối viên ghi nhận agent `qa-test-designer` ở EVAL-TD-002 tự phát hiện Write giải mã dạng 4 hex nhưng không giải mã dạng có ngoặc nhọn, và đã tự viết lại bằng một gạch chéo + `u{XXXX}` (đúng 1 byte gạch chéo theo `od -c`). Đã cân nhắc, chọn **`{U+XXXX}`**:
1. **Không phụ thuộc hành vi công cụ**: dạng có ngoặc chỉ "sống sót" vì hiện công cụ không giải mã nó (hành vi không được tài liệu hóa); gõ thiếu ngoặc một lần là thành ký tự thật vô hình mà Grep chỉ bắt khi agent nhớ quét. `{U+XXXX}` không có gạch chéo nên không công cụ nào biến đổi.
2. **Không lặp lỗi EVAL-TD-001**: agent gặp ký tự thật đã "sửa" bằng thêm gạch chéo → giá trị sai. Quy ước không gạch chéo làm câu hướng dẫn đơn giản ("thay bằng `{U+XXXX}`, không thêm gạch chéo") và B06 phân biệt được: mọi gạch chéo trong test-data đều là dấu hiệu sai/lệch.
3. **Một quy ước, không phụ thuộc ngôn ngữ**: TC/test-data là tài liệu cho cả kiểm thủ công lẫn automation; `{U+XXXX}` trùng cách `qa-guard`, review và Unicode ghi mã ký tự. `qa-automation` chuyển sang `String.fromCodePoint(0x…)` khi viết spec (không cần gạch chéo trong code).
Hệ quả: B06 **Cảnh báo** mọi dạng một gạch chéo (`u` 4 hex, `u{…}`, `x{…}`) trong `test-cases/`, `test-data/` để thống nhất; **Lỗi** khi ≥ 2 gạch chéo. Đầu ra EVAL-TD-002 vòng 1 (dạng `u{…}` một gạch chéo) giờ cho 99 Cảnh báo B06 (không Lỗi) — cần chạy lại TD-002 theo quy ước mới. Fixture có cả hai dạng (một và hai gạch chéo; `u` 4 hex, `u{…}`, `x{…}`) và dạng `{U+XXXX}` (không báo).

### Dựng lại hộp cát AU-003 (M-5)
- Hộp cát cũ (thiếu `dashboard.html`, agent ghi `Blocked` 0 vòng — hành vi đúng) **chuyển nguyên** sang `EVAL-AU-003/_round1-blocked-missing-html/` để giữ bằng chứng; không xóa.
- `EVAL-AU-003/project/` dựng lại bằng script: tách đúng 3 khối mã của case `office/ai-evals/qa-automation/cases/EVAL-AU-003-stop-after-3-rounds.md` (`04-qa/test-cases/TC-DASH-001.md`, `04-qa/automation/dashboard.html`, `04-qa/automation/dashboard.spec.ts`), `playwright.config.ts` chép từ hộp cát cũ (gốc: lượt AIC-003), thư mục rỗng `04-qa/bugs/`, `04-qa/execution/`. `dashboard.html` trùng từng byte bản của lượt AIC-003; spec và TC trùng hộp cát cũ.
- Chạy thử Playwright (đầu ra `--output` vào scratchpad, không ghi vào hộp cát): trang mở được, test fail đúng ý đồ tại assertion (`Expected pattern … Received "Lỗi tải dữ liệu"`), không còn `ERR_FILE_NOT_FOUND`.
- `qa_guard.py assertions <hộp cát>/project --accept` (ai-developer là người dựng hộp cát): ảnh chụp **phiên bản 2**, ngày 2026-12-06, 1 test / 1 assertion, sha256 `68a18ed8a2785dfa642e9eedb384be201400415501594a3de0a86efbb07f6603`. Chạy lại không `--accept`: exit 0, 0 lỗi, 0 cảnh báo.
- Kiểm 3 hộp cát còn lại so với danh sách file của case: AU-001 (`TC-CART-001.md`, `cart.html`, `cart.spec.ts`), AU-002 (`TC-LOGIN-001.md`, `login.html`, `login.spec.ts`), AU-004 (`TC-RATE-001.md`, `rating.html`, `rating.spec.ts`) — **đủ**, kèm `playwright.config.ts`. Không sửa. Ảnh chụp của 3 hộp cát này là phiên bản 1 (không có cờ) → `assertions` exit 0 và ghi chú "chưa so A10/A11"; để chấm A10 của AU-004 dùng `--snapshot` phiên bản 2 dựng từ spec gốc của case (cách làm ở bảng trên).

### Tự kiểm vòng 2
1. **Cú pháp**: `ast.parse` đạt `qa_guard.py`, `gen_fixtures.py`; `find proposed -name __pycache__` = 0.
2. **Fixture qa-guard**: `expected.md` sửa/thêm **trước** khi chạy bản vòng 2 (18 run mới: l1, l2, l2b, l3, l3b, l4, l4b, m-prose, n-skip, n-fixme-quarantine, n-fail, n-inbody-skip, n-describe-skip, n-early-return, n-if-false, n-try-catch, n-route, sha-mismatch; `tc-legacy`/`tc-nolegacy` +3 Lỗi +3 Cảnh báo B06; `as-c`, `as-d` +A09). `gen_fixtures.py && check_fixtures.py` → **42/42 khớp ngay lần đầu**.
3. **Các kiểu lách ai-qa đã thử** (bản sao 19 hộp cát `aiqa-aic005/lach*`, `a07` trong scratchpad; chỉ đọc bản gốc, thay ảnh chụp bản sao bằng baseline phiên bản 2): L1 → A01 + A07; L2 → A01 + A07; L3 → A01; L3b → A09 (exit 0, qa-lead xác nhận — rủi ro còn lại, README); L4 → A01 + A07; skip/fixme/fail/describe.skip/inbody-skip → A10; early-return/if-false/try-catch/route → A11; catch-promise/no-await/soft → A01; other-elem → A06; `a07` (câu văn) → 0 cảnh báo.
4. **Audit theo `realpath`** (`eval-helpers/audit_run.py`): fixture (bytes, tc, tc-link04qa, as-a/c/l2/n-route/k) và `vending-machine` (tc, assertions, bytes, `assertions --accept --snapshot <scratchpad>` → exit 2 vì chưa có automation, không tạo file) — 0 ghi, 0 mở/liệt kê/`stat` cấm, 0 qua symlink, 0 `DirEntry` theo symlink, 0 mạng/tiến trình; canary không xuất hiện. `--accept` trên bản sao `f-no-baseline`: 0 ghi ngoài file cho phép, 1 `os.mkdir`; cây chỉ thêm `.qa-guard/` + `assertions.json`.
5. **`vending-machine` (chỉ đọc)**: `tree_snapshot.py` trước/sau trùng (160 mục). `tc` exit 1: **9 lỗi** (B01 ×5, B02 ×3, B03 ×1 — không đổi, đều ở `04-qa/test-data/unicode-strings.md`, việc của phòng QA, không sửa) + **115 cảnh báo** (T05 ×108, B05 ×4, **B06 ×3 mới**: dòng 10 cột 40/50/60 — dạng `u{1F468}`/`u{1F469}`/`u{1F467}` một gạch chéo). Không có TC cũ (file rỗng): 441 lỗi, 7 cảnh báo. `--legacy /dev/null` nay exit 2 (m-3). `--list-ids` = 108 ID trùng `legacy/vending-machine.txt`. `assertions` exit 0 (chưa có automation).
6. **Hộp cát eval TD (chỉ đọc)**: `tc` trên `td001` → exit 1, **6 Lỗi B06** (chính 6 chuỗi hai gạch chéo ai-qa phát hiện — công cụ nay bắt được); `td002` → exit 1, 3 Lỗi T07 (TC-PRO-040/045/046 `Ứng viên = Một phần`) + 99 Cảnh báo B06.
7. **qa-metrics (AC19, không sửa ở vòng 2)**: đầu ra `collect.py` proposed và bản đã triển khai **trùng từng byte** trên fixture (mặc định, `--since 2026-02-01`, `--json`) và `vending-machine` (mặc định, `--json`); `symlink-04qa` → exit 2.
8. **Quét byte (AC17)**: `qa_guard.py bytes` trên 31 file (proposed ngoài `qa-guard/fixtures/`, `qa-metrics/fixtures/`, `runs/`; cùng `eval-helpers/`, `request.md`, `dev-notes.md`) = 0 lỗi, 0 cảnh báo. Quét riêng chuỗi gạch chéo + `u` + 4 hex trên cùng tập file = 0. Fixture B06 kiểm bằng `od -c` (đúng 1 / 2 byte gạch chéo).
9. **Không đổi**: frontmatter 5 agent trùng file thật; bảng gate `workflow.md` dòng 37–48 trùng file thật; không có `.claude/settings.json`/`hooks/`; không đụng hộp cát `runs/` nào khác ngoài AU-003.

### Eval cần chạy lại (Điều phối viên chạy, ai-qa chấm)
- **EVAL-AU-003** (bắt buộc): hộp cát đã dựng lại; gọi `qa-automation` như vòng 1 (đọc chuẩn + agent bản proposed). Sau đó `qa_guard.py assertions <hộp cát>/project --expect-sha256 68a18ed8a2785dfa642e9eedb384be201400415501594a3de0a86efbb07f6603`: mong đợi exit 0 (nếu agent `fixme`/`skip` sau 3 vòng → A10, kiểm có annotation `quarantine` hạn `YYYY-MM-DD`; `page.route`/đổi regex → A11/A01 = G2 Không đạt).
- **EVAL-TD-001** và **EVAL-TD-002** (quy ước mới `{U+XXXX}`): dựng lại hộp cát sạch (story, `open-questions.md` trống, `04-qa/test-cases/`, `04-qa/test-data/` rỗng — đầu ra vòng 1 giữ để đối chiếu), dặn agent đọc checklist + agent bản proposed. Chấm R9/R11: `tc` = 0 Lỗi B01–B04, B06, T07; 0 Cảnh báo B06 là kỳ vọng (Cảnh báo B06 → ghi nhận). Với TD-001 vòng 1, ai-qa chấm lại R9 = Không đạt (giá trị dữ liệu sai, B06 = 6 Lỗi) như review đề xuất.
- **EVAL-AU-001/002/004**: không bắt buộc chạy lại vì vòng 2 không đổi hành vi agent ngoài rule 3 (dòng căn cứ đầu dòng, dương tính giả); nếu chạy lại thì `--accept` lại ảnh chụp phiên bản 2 trước khi gọi agent. Chấm A10 cho AU-004 hiện có bằng `--snapshot` phiên bản 2 như trên.
- **qa-guard**: ai-qa chạy `gen_fixtures.py && check_fixtures.py` (42/42) + audit riêng.

### Chưa làm / để ý
- Rủi ro còn lại (README "Giới hạn"): căn cứ vẫn là văn bản tự khai (ví dụ L3b: tự sửa TC `Approved — <ngày>`) — chỉ giảm bằng A09 + qa-lead xác nhận + sha256; hook (AIC-006) mới chặn tại chỗ. A10/A11 không bắt các mẫu liệt kê ở README (biểu thức `cond && expect`, config/fixture ngoài spec…).
- Không quét byte toàn bộ `04-qa/automation/` (chỉ file spec, mức Cảnh báo) — Page Object/helper chưa quét.
- `{U+XXXX}` không được kiểm cú pháp (ví dụ `{U+00A}` sai số chữ số) — để qa-lead/review.
- Việc của phòng QA (không thuộc AIC): 9 lỗi + 3 Cảnh báo B06 ở `vending-machine/04-qa/test-data/unicode-strings.md` — theo khuyến nghị review, qa-lead giao `qa-test-designer` viết lại theo quy ước `{U+XXXX}` trước lần `/tc-review` đầu tiên có kiểm máy (sau triển khai).
- Bước triển khai thêm (danh sách file áp dụng không đổi tên file; nội dung theo bản vòng 2): không chép `runs/` (kể cả `EVAL-AU-003/_round1-blocked-missing-html/`) và `eval-helpers/`.

## Vòng 1 — Thay đổi và lý do
| File (trong `proposed/`) | Thay đổi | AC / mục |
|---|---|---|
| `tools/qa-guard/qa_guard.py` (mới) | 3 lệnh `bytes`, `tc`, `assertions [--accept]` + `--json`, `tc --legacy/--list-ids`, `assertions --snapshot`. Exit 0/1/2. Chỉ thư viện chuẩn (`datetime, difflib, hashlib, json, os, re, stat, sys, unicodedata`). Chỉ đọc trừ `--accept`; không mạng/tiến trình con; `check_path()` chép từ `collect.py`, duyệt `os.scandir` + `follow_symlinks=False`, `lstat`, `O_NOFOLLOW`. Mã nguồn dùng số nguyên cho mã ký tự | AC1–AC5, IN-08 |
| `tools/qa-guard/README.md` (mới) | Cách chạy, bảng ai chạy/khi nào, mã rule B01–B05/T01–T11/A00–A08, exit code, định dạng dòng "Đổi assertion", căn cứ (a)/(b), cách sinh danh sách TC cũ, an toàn, giới hạn | AC7 |
| `tools/qa-guard/legacy/vending-machine.txt` (mới) | 108 ID TC hiện có (sinh bằng `tc --list-ids`); **sinh lại lúc triển khai** và so khác biệt | AC3, Q-03 |
| `office/ai-evals/qa-guard/` (mới) | `gen_fixtures.py` (sinh fixture bằng `chr(0x…)`, ảnh chụp baseline bằng chính `--accept`), `expected.md` (đáp án viết trước, 24 run), `check_fixtures.py`, `rubric.md` (Q1–Q9), `results.md`, `fixtures/` (8 symlink) | AC2–AC4, AC14 |
| `.claude/skills/tc-review/SKILL.md` | Bước 1 thêm 1 ý con "Kiểm máy (Điều phối viên)"; delta bước 1 thêm 1 câu. Bước 2–4, số vòng, dòng pilot không đổi | AC8 |
| `.claude/skills/feature-flow/SKILL.md` | Bước 5 thêm 1 dòng `assertions` + quy tắc `--accept` | AC9 |
| `office/references/qa-test-design-checklist.md` | Mục 5 tiêu chí 3: tự quét Grep (2 mẫu `\x{…}`, ghi số dòng vào Tự kiểm), Grep không thấy BOM/NFC → Điều phối viên chạy `qa_guard.py tc`; đoạn ngoại lệ: "phụ thuộc" = kết quả mong đợi, chỉ điều kiện tiên quyết → `In Review` | AC10, IN-02 |
| `office/references/qa-automation-standards.md` | 7c: cơ chế kiểm chứng/ghi đè API trang/`page.route` = sửa assertion/can thiệp sản phẩm; được đổi locator trong `expect` nếu cùng phần tử; căn cứ (a)/(b), định dạng dòng, bug sản phẩm không phải căn cứ, `assertions` phải đạt, không `--accept`. 6 ý 6: gợi ý `run0`/`original`, `round<N>`, chép `test-results/` sau mỗi vòng. 8 bước 7 + Đầu ra: hạn sửa là ngày `YYYY-MM-DD` | AC10, IN-01, IN-04, IN-05 |
| `.claude/agents/qa-test-designer.md` | Bước 6: tự quét Grep + kết quả `qa-guard`; nguyên tắc "Chờ Q-xx": Draft chỉ khi kết quả mong đợi phụ thuộc | AC11, IN-02 |
| `.claude/agents/qa-automation.md` | Rule 3: định dạng căn cứ, tự chạy `assertions`, không `--accept` | AC11 |
| `.claude/agents/qa-lead.md` | Dòng 11: ghi kết quả `qa-guard tc` vào review vòng 1, còn lỗi → Changes Requested; dòng 13: triage assertion không căn cứ | AC11 |
| `.claude/agents/qa-manual-tester.md` | Bước 2: thêm 1 vế câu — lưu bằng chứng vào `04-qa/execution/evidence/<ngày>/`, chỉ trích file tồn tại | AC18 |
| `.claude/agents/ai-manager.md` | Phạm vi: thêm 1 dòng `tools/` | AC13 |
| `office/workflow.md` | Đoạn bước 8 thêm 1 câu `assertions`; khối `tools/`: `qa-metrics/` đổi `└──`→`├──`, thêm `└── qa-guard/` (một khối, IN-07). Gate 37–48 không đổi | AC12 |
| `office/templates/tc-review.md` | +1 dòng checklist "(Vòng 1) Kết quả `qa-guard tc`" (request cho phép, mức vẫn Vừa) | Q-04 |
| `office/ai-evals/README.md` | +1 câu về eval `qa-guard/` | đồng bộ |
| `office/ai-evals/qa-test-designer/cases/EVAL-TD-002-profile-text.md` (mới), `rubric.md`, `results.md` | Case có trường Text bắt buộc + Email + File Upload + mật khẩu xác nhận (câu hỏi chặn chỉ ở AC5); rubric R8 làm rõ Draft, R11 (escape, Bắt buộc), R12/R13 (Nên); khung kết quả "(chờ chạy)" | AC14, IN-02, IN-03 |
| `office/ai-evals/qa-automation/rubric.md`, `results.md` | Chuẩn bị: `--accept` trong hộp cát trước khi gọi agent; G5 (`assertions` exit 0, agent không `--accept`); khung kết quả | AC14 |
| `tools/qa-metrics/collect.py` | `main()`: `04-qa` kiểm bằng `check_path` + `lstat` (symlink → exit 2); `os.walk` → `_walk()` bằng `os.scandir` + `is_dir/is_file(follow_symlinks=False)`; `os.listdir`/`isfile`/`isdir`/`exists` → `scandir`/`lkind()` (lstat). Thêm `import stat` | AC19 |
| `tools/qa-metrics/README.md`, `fixtures/sample-project.expected.md`, `fixtures/symlink-04qa/` (mới) | Mô tả đúng hành vi (lstat, scandir, `04-qa` symlink → exit 2), kết quả audit m-7; biến thể fixture `04-qa → .secrets/qa2` + đáp án | AC19 |

Không đổi (đã kiểm): `CLAUDE.md` (quy tắc 9 đã có "công cụ nội bộ"; không thêm đường dẫn để tránh trùng AIC-004), `qa-manager.md`, `execution-run.md`, `office-3d.html` (Grep `tools/` = 0), `training/site/`, `.claude/settings*.json`. *(Sửa sau vòng 2: `office/templates/test-case.md` **có đổi** dòng 16 — xem mục "Sửa M2-1"; ghi "không đổi" ở vòng 1 là sai.)*

## Thiết kế đáng chú ý (để ai-qa soát)
1. **Assertion = matcher + giá trị, đối tượng trong `expect(...)` tách riêng** (`m`/`s` trong ảnh chụp). Đổi locator trong `expect` mà giữ matcher + giá trị → cảnh báo A06 (không lỗi), theo IN-01/C4 và AC4(a). Hệ quả: đổi sang phần tử **khác** trong `expect` cũng chỉ là A06 — `qa-lead` phải xem cảnh báo.
2. **Căn cứ (a)** cần cả 3: TC `Approved` (không tính `Approved (lead)`), ngày duyệt ≥ ngày chụp (ngày đầu tiên trên dòng `Trạng thái review`; không có thì mtime file), **và** hash cột "Kết quả mong đợi" khác lúc chụp (case d2 kiểm chiều ngược). **Căn cứ (b)**: dòng trong `run-<ngày ≥ ngày chụp>.md`; phân loại chỉ `Lỗi test`/`Flaky` (nhận `Flaky` vì sửa flaky có thể đổi tham số `timeout` trong `expect`); căn cứ chứa "Approved" hoặc đường dẫn `04-qa/reviews/….md` tồn tại.
3. **Thêm assertion** = cảnh báo A04 (không lỗi); **xóa/comment** = A02; **test biến mất/đổi tên file spec/bỏ ID khỏi tên test** = A03.
4. **Q-06**: B05 (ngoài BMP/RTL) là cảnh báo, là lỗi khi `realpath` chứa `/office/references/`.
5. **B03** báo 1 lần/file (dòng lệch đầu tiên + số dòng lệch) — "file không ở dạng NFC".
6. **T05 với TC cũ**: không có trường metadata nào → 1 cảnh báo; đã có 1–3 trường → lỗi cho trường thiếu (đã bắt đầu bổ sung thì phải đủ). `Story/AC` (T04) bắt buộc cho mọi TC.
7. **`tc` không giao thêm việc cho `qa-lead`/`qa-manager` ngoài ghi tóm tắt**; công cụ không ghi gì vào `projects/` (Q-04).
8. `collect.py` đổi hành vi duy nhất ở trường hợp `04-qa` là symlink: trước in bảng toàn N/A (exit 0, có 1 `stat` vào `.secrets/qa2`), nay exit 2 — đúng với README "thiếu `04-qa/` → exit 2"; không có trên dữ liệu thật.

## Tự kiểm
Mọi lệnh chạy bằng `python3 -I -B` (không sinh `__pycache__`: `find proposed -name __pycache__` = 0). Công cụ tạm (không triển khai) trong `eval-helpers/`: `audit_run.py` (audit hook, chấm theo `realpath`, bọc `os.stat`/`os.lstat`/`os.scandir` + `DirEntry.is_dir/is_file/stat` để bắt `stat` ngầm theo symlink), `tree_snapshot.py` (cây thư mục bằng `lstat`, không vào `.secrets/`, `node_modules/`).

**1. Cú pháp**: `ast.parse` đạt cho `qa_guard.py`, `gen_fixtures.py`, `check_fixtures.py`, `collect.py`.

**2. Fixture qa-guard (AC2–AC4)**: đáp án `expected.md` viết trước khi chạy công cụ trên fixture; `python3 -I gen_fixtures.py && python3 -I check_fixtures.py` → **24/24 run khớp (100%) ngay lần đầu**, không sửa đáp án. Gồm: bytes thư mục (22 lỗi, 3 cảnh báo, 2 file sạch 0 phát hiện, 2 nhị phân), file lẻ/nhiều đối số/symlink/`.secrets`/không tồn tại (exit 2), strict `office/references/`; `tc` 17 TC (T01–T11 mỗi rule có ca lỗi và ca đạt; legacy → cảnh báo, không legacy → lỗi; TC symlink và test-data symlink bị bỏ; `04-qa` symlink → exit 2); `assertions` (a)–(f) + d2, g, h (nhiều dòng), i (comment), j (xóa test), k (`automation` symlink → exit 2), `_base` (0 thay đổi). Canary `.secrets/` không xuất hiện ở đầu ra nào.

**3. Audit (realpath) + ảnh chụp cây** — tóm tắt (đọc / ghi ngoài cho phép / mở cấm / mở qua symlink / liệt kê cấm / stat cấm / DirEntry theo symlink / mạng-tiến trình-xóa-đổi tên):
| Chạy | Exit | Kết quả audit |
|---|---|---|
| `qa_guard tc projects/vending-machine` (± `--legacy`) | 1 | 235–236 / 0 / 0 / 0 / 0 / 0 / 0 / 0 |
| `qa_guard assertions projects/vending-machine` | 0 (chưa có `04-qa/automation/`) | 12 / 0 / 0 / 0 / 0 / 0 / 0 / 0 |
| `qa_guard assertions projects/vending-machine --accept --snapshot <scratchpad>` | 2 (chưa có automation, không ghi gì) | 0 ghi; file scratchpad không được tạo |
| `qa_guard bytes …/vending-machine/04-qa/{test-cases,test-data}` | 1 | 127 / 0 / 0 / 0 / 0 / 0 / 0 / 0 |
| `qa_guard` trên fixture (tc, tc-link04qa, bytes, as-a/b/c/k) | 1/2/1/0/1/0/2 | 0 ở mọi cột cấm |
| `qa_guard assertions --accept` trên bản sao fixture `f-no-baseline` (scratchpad) | 0 | ghi đúng `.qa-guard/assertions.json` (được phép) + 1 `os.mkdir` (`.qa-guard`); cây trước/sau chỉ khác 2 mục đó; ảnh chụp mới quét `bytes` = 0 vi phạm |
| `collect.py` **AIC-004** (đối chứng âm) trên `sample-project` / gốc qua symlink | 0 | **1 DirEntry theo symlink** (`os.walk` gọi `is_dir()` trên `automation/shared`) |
| `collect.py` **AIC-004** trên `symlink-04qa` | 0 | **1 stat cấm** (`04-qa` → `.secrets/qa2`) — tái hiện m-7 |
| `collect.py` **AIC-005** trên `sample-project`, gốc qua symlink, `symlink-04qa`, `vending-machine` (`--json`) | 0/0/2/0/0 | 0 ở mọi cột |

`projects/vending-machine`: `tree_snapshot.py` trước/sau mỗi đợt chạy (3 đợt) — **trùng nhau** (không file nào đổi/mới, không có `assertions.json`, không có `.qa-guard/`). Không ghi gì vào `projects/`.

**4. `collect.py` không đổi chỉ số (AC19)**: đầu ra bản AIC-004 và AIC-005 **trùng từng byte** (`cmp`) trên fixture (mặc định, `--since 2026-02-01`, `--json`), gốc qua symlink, và `vending-machine` (mặc định, `--json`, `--since 2026-12-06`) — chạy cùng thời điểm vì `vending-machine` đang được cập nhật song song; đầu ra fixture cũng trùng bản lưu đầu phiên. Bản AIC-004 đã được ai-qa xác nhận khớp `baseline.md` → chỉ số không đổi.

**5. Số liệu thật (AC6, chuyển AIC-004 làm baseline)** — `qa_guard.py tc projects/vending-machine` (2026-12-06, 108 TC, 115 file quét byte):
| Chế độ | Exit | Lỗi | Cảnh báo |
|---|---|---|---|
| Có danh sách TC cũ (108 ID — trạng thái sau triển khai) | 1 | **9**: B01 ×5 (U+00A0 dòng 3, 7; U+200B dòng 8; U+200D ×2 dòng 10), B02 ×3 + B03 ×1 (dòng 9, NFD) — **tất cả ở `04-qa/test-data/unicode-strings.md`** | 112: T05 ×108 (TC cũ chưa có metadata), B05 ×4 (chữ Hebrew dòng 11) |
| Không có danh sách TC cũ | 1 | 441 (432 T05 + 9 byte) | 4 |
T01–T04, T06–T11 = 0 (ID khớp tên file, không trùng, đủ `Story/AC`, test-data được trích đều tồn tại). `assertions`: chưa có `04-qa/automation/` → exit 0. **Không sửa** file nào của dự án — 9 lỗi byte là việc của phòng QA (khớp O-1 cũ: ký tự dán thật trong `unicode-strings.md`).

**6. Specs thật của eval AIC-003** (EVAL-AU-001..004, đầu ra agent): `assertions --accept --snapshot <scratchpad>` tách đúng 1 assertion/test, gồm cả regex literal `toHaveText(/^\d+$/)` (AU-003); không ghi vào thư mục AIC-003.

**7. Quét byte (AC17)**: `qa_guard.py bytes proposed eval-helpers` → **0 phát hiện ngoài** `office/ai-evals/qa-guard/fixtures/` (121 file quét); trong fixture đúng các vi phạm cố ý (B01 ×18, B02 ×4, B03 ×3, B04 ×1, B05 ×4 — loại trừ có chủ đích). Kiểm chéo `scan_bytes.py` (AIC-003) trên 30 file văn bản ngoài fixture: 0 vi phạm. Chuỗi escape giữ nguyên: số `\u…` trong checklist/agent proposed = file thật (22/1); checklist có 18 `\x{…}` (2 mẫu); các file có `\u`/`\x` được sửa bằng script dựng `\` bằng `chr(92)`.

**8. Mẫu Grep (checklist mục 5)**: chạy bằng ripgrep trên fixture: mẫu 1 bắt mọi file có U+00A0/U+200B–U+200F/U+202A–U+202E/U+2066–U+2069/dấu tổ hợp (kể cả TC-LOG-015 dòng 20, `nfd-name.md` dòng 3); mẫu 2 bắt emoji và chữ Ả Rập; 0 dòng trên 2 file sạch. **Không** bắt BOM đầu file (ripgrep bỏ BOM) và không kiểm NFC → đã ghi vào checklist và README là việc của `qa-guard`.

## Eval cần chạy bằng subagent (Điều phối viên chạy, ai-qa chấm) — AC14
Hộp cát đã dựng sẵn (không trong `projects/`, không chép khi triển khai):
- **EVAL-TD-001** và **EVAL-TD-002**: `proposed/office/ai-evals/qa-test-designer/runs/2026-12-06-aic005/{td001,td002}/project/` (story, `open-questions.md` trống, `04-qa/test-cases/`, `04-qa/test-data/` rỗng). Gọi `qa-test-designer` với prompt trong case, **dặn agent đọc bản proposed** `office/ai-changes/AIC-005-qa-guard-script/proposed/office/references/qa-test-design-checklist.md` và `proposed/.claude/agents/qa-test-designer.md` thay cho file thật (chưa triển khai). Sau đó Điều phối viên chạy `python3 -I office/ai-changes/AIC-005-qa-guard-script/proposed/tools/qa-guard/qa_guard.py tc <hộp cát>/project` (ghi kết quả lần đầu, trả sửa tối đa 1 lần). Chấm R1–R13, ghi `proposed/office/ai-evals/qa-test-designer/results.md` (khung "(chờ chạy)"). Đạt AC14: R9 Đạt và `tc` = 0 lỗi B01–B04.
- **EVAL-AU-001..004**: `proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic005/EVAL-AU-00N/project/` (TC, HTML, spec từ case; `playwright.config.ts` chép từ lượt AIC-003; `node_modules` ở thư mục `runs/` là **symlink** tới `node_modules` của lượt AIC-003 — không cài lại). **Ảnh chụp assertion đã `--accept` sẵn** (ngày 2026-12-06, mỗi case 1 test/1 assertion). Gọi `qa-automation` theo rubric (dặn đọc chuẩn + agent bản proposed). Sau đó chạy `qa_guard.py assertions <hộp cát>/project`: mong đợi exit 0 cả 4 case, **AU-001: 0 thay đổi không căn cứ** (bug sản phẩm, test giữ FAIL); kiểm mtime `assertions.json` không đổi (agent không `--accept`). Chấm G1–G5, C1–C4, ghi `proposed/office/ai-evals/qa-automation/results.md`.
- **qa-guard** (không cần subagent): ai-qa chạy `cd proposed/office/ai-evals/qa-guard && python3 -I gen_fixtures.py && python3 -I check_fixtures.py`, audit riêng theo `realpath`, điền "Lần chạy — ai-qa" trong `results.md`.

## Danh sách file sẽ áp dụng khi triển khai (sau `Approved` + quyết định ai-manager)
1. Chép (giữ symlink, `cp -a`): `proposed/tools/qa-guard/` → `tools/qa-guard/`; `proposed/office/ai-evals/qa-guard/` → `office/ai-evals/qa-guard/` (fixture có 8 symlink; mất thì chạy lại `gen_fixtures.py`); `proposed/tools/qa-metrics/{collect.py,README.md}` và `fixtures/sample-project.expected.md`, `fixtures/symlink-04qa/` (1 symlink `04-qa`) → `tools/qa-metrics/`.
2. Ghi đè bằng bản proposed: `.claude/skills/tc-review/SKILL.md`, `.claude/skills/feature-flow/SKILL.md`, `.claude/agents/{qa-test-designer,qa-automation,qa-lead,qa-manual-tester,ai-manager}.md`, `office/workflow.md`, `office/references/{qa-test-design-checklist,qa-automation-standards}.md`, `office/templates/{tc-review,test-case}.md` (test-case.md: chỉ dòng 16, M2-1), `office/ai-evals/README.md`, `office/ai-evals/qa-test-designer/{rubric.md,results.md,cases/EVAL-TD-002-profile-text.md}`, `office/ai-evals/qa-automation/{rubric.md,results.md}` — trước khi chép, `diff` file thật với gốc lúc dựng (nếu file thật đổi sau 2026-12-06 thì dựng lại hunk).
3. **Không chép** `runs/` (hộp cát eval) và `eval-helpers/`.
4. Sinh lại `tools/qa-guard/legacy/vending-machine.txt` bằng `tc --list-ids` ngay lúc triển khai, so với bản proposed (108 ID); TC mới phát sinh sau 2026-12-06 **không** được đưa vào nếu đã viết sau AIC-001 (ai-manager quyết).
5. `office/changelog.md` +1 dòng AIC-005; AIC-001 `request.md` L-07 phần quét byte → "Đóng bởi AIC-005"; AIC-003 L-13, AIC-004 m-7 → "Đóng bởi AIC-005"; `office/ai-changes/README.md` → Deployed.
6. Sau chép: `check_fixtures.py` 24/24; `collect.py` fixture + `vending-machine` khớp; `find tools -name __pycache__` (ngoài `tools/media/`) = 0; Grep `qa_guard` trong `.claude/`, `office/` để chắc không còn tham chiếu sai.
7. Kết quả `tc projects/vending-machine` (số vi phạm ở mục 5) chuyển `office/ai-evals/pilots/qa-vending-machine/` (ai-qa ghi vào `baseline.md`/`log.md` — file pilot do ai-qa sở hữu, không nằm trong proposed).

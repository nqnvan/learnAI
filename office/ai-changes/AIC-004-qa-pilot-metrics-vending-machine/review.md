# Review AIC-004 — Vòng 2

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | **Approved** — được phép triển khai (điều kiện ở mục "Điều kiện triển khai") |

Tóm tắt: M-1, M-2 (Bắt buộc) và m-3…m-6 đã sửa. ai-qa tự tấn công symlink trên bản sao fixture (7 biến thể, 25+ đường tấn công) dưới audit hook riêng chấm theo `realpath`: **0** lần mở/liệt kê vào `.secrets/`, 0 lần mở qua symlink, 0 lần ghi, chuỗi canary trong `.secrets/` không xuất hiện ở đầu ra, chỉ số không bị đổi. Hook bắt được lỗi của bản vòng 1 (đối chứng âm). Fixture khớp đáp án; `vending-machine` khớp baseline (phụ lục `diff` = 0), dự án không đổi. Còn 1 lỗi Minor mới (m-7, không chặn).

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Đạt | AC3 (fixture + đáp án viết trước) mở rộng có symlink, `--since`; AC2 baseline thêm "Độ nhạy M6" |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | `collect.py` import vẫn chỉ `json`, `os`, `re`, `sys`; tài liệu tiếng Việt, ID tiếng Anh |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | `workflow.md` khối `tools/` có `media/` + `qa-metrics/`; README công cụ, README pilot (bước 3 `--since`, độ nhạy M6), `baseline.md` thống nhất |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt | `workflow.md` dòng 1–67 trùng file thật, bảng gate 37–48 trùng; `diff` proposed AIC-003 ↔ AIC-004: `204a205`, `205a207,210` (chỉ hunk AIC-004); `changelog.md` 16a17, `release-gate/SKILL.md` 14a15 như vòng 1. Công cụ chỉ đọc, không theo symlink (kiểm ở dưới) |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | Fixture, `--since`, lỗi dùng, `vending-machine` — mục "Chạy thử" |
| 6 | AI eval | Không áp dụng | Không đổi hành vi agent ngoài 1 dòng nhật ký pilot (vòng 1 đã kiểm) |

## Kiểm từng mục vòng 1
| Mục | Kết quả | Bằng chứng |
|---|---|---|
| M-1 (Bắt buộc) — symlink | **Đã sửa** | Đọc lại `collect.py`: `check_path()` kiểm từng thành phần từ `realpath(root)` (tên cấm trước `islink`), thành phần là symlink → bỏ, `realpath` phải trong gốc; dùng ở `list_files` (thư mục nguồn, từng file, từng thư mục con khi duyệt), `read_lines` (kiểm lại + `O_NOFOLLOW`), `safe_exists` (`_traceability.md`, ứng viên bằng chứng), `safe_isdir` (`automation/`, `05-release/`). Tấn công + audit: mục "Tấn công symlink" |
| M-2 (Bắt buộc) — độ nhạy M6 | **Đã sửa, khớp số ai-qa đếm** | `baseline.md` dòng 24–38: số chính 84.6% (11/13); +dòng `PASS (…)` có lỗi `results.md:8, :35, :44` → 68.8% (11/16); B-list khử trùng 9/14 = 64.3% với B-01/04/05/06/11 trong TC Approved; trùng `:19↔:42`, `:7↔:14`, `:29↔:30`; sót B-07, B-08, B-13; quy tắc so sánh "không diễn giải M6 giảm do đổi định dạng ghi". Trùng từng số với `review.md` vòng 1 dòng 43–45; ai-qa đọc lại `results.md` dòng 7, 8, 14, 19, 29, 30, 35, 42, 44 — khớp. Ô M6 dòng 19 trỏ tới đoạn này; README Giới hạn dòng 64 có ý đề xuất |
| m-3 — M4 chỉ TC automation | **Đã sửa** | `TEST_TITLE_RE` lấy ID trong tên test `*.spec.*`/`*.test.*`; fixture: M4 33.3% 1/3, loại TC-LOG-004 (dòng chạy tay) — khớp đáp án (không lọc sẽ 1/4) |
| m-4 — `--since` | **Đã sửa** | `--since 2026-02-01` và `--since=2026-02-01`: M1 50.0% 1/2, M2 0.0% 0/2, M3 0, "File review ngoài đợt: 2026-01-10-round1.md" — khớp đáp án; `--since` thiếu giá trị / `2026-1-1` → exit 2. `vending-machine --since 2026-12-06`: M1 0/57, M2 11/57 (đúng như giới hạn "không mở rộng dải ID" đã ghi README dòng 65) |
| m-5 — dòng M3 không khớp | **Đã sửa** | `vending-machine`: 9 dòng `→TK?` (`lead-review.md:77–84`, `manager-review.md:45`) = 9 dòng Must/Should của baseline |
| m-6 — khối `tools/` | **Đã sửa** | `workflow.md` dòng 208–210 đúng đề xuất; AIC-005 IN-07 ghi thêm `qa-guard/` vào cùng khối |
| Chuyển AIC-005 | **Đúng** | IN-07 (m-6); IN-08 ghi rõ là đề xuất của ai-developer (không theo symlink cho `qa_guard.py`) — hợp lý, ai-qa ủng hộ đưa vào AC của AIC-005 |

## Tấn công symlink (ai-qa tự làm)
Bản sao `cp -a` (giữ 3 symlink) ở scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aiqa-r2/fx/`; mỗi `.secrets/` chứa file canary `CANARY-SECRET-XYZ` có dòng "Changes Requested"/"Đã sửa"/test spec/run giả để mọi rò rỉ đều làm đổi chỉ số. Audit hook riêng `/private/tmp/claude-501/s/580294641584/scratchpad/aiqa-r2/tools/audit_run.py` (`sys.addaudithook` cho `open`/`os.listdir`/`os.scandir`/mạng/tiến trình/xóa/đổi tên; bọc `os.stat`/`os.lstat`; chấm `open`/`listdir`/`stat` theo `realpath`, `lstat` theo `realpath(thư mục cha)`; đếm lần mở có thành phần symlink).

| Biến thể | Tấn công | Kết quả chỉ số | Audit (mở vào `.secrets`/qua symlink/ghi/liệt kê cấm/stat cấm/khác) | Canary ở đầu ra |
|---|---|---|---|---|
| base | 3 symlink của fixture | Khớp đáp án 100% (8 chỉ số + "Bỏ qua" đúng 4 mục) | 0/0/0/0/0/0 | 0 |
| v1 | Symlink file ở mọi nguồn: `test-cases/TC-LOG-007.md`, `reviews/` (tới `.secrets`, tới file **ngoài dự án**, **chuỗi** link→link→`.secrets`), `execution/run-2026-02-02.md`, `bugs/BUG-003.md`, `automation/x.spec.ts`, thư mục `automation/nested/dirlink` ra ngoài dự án | Không đổi so với base; 13 mục "Bỏ qua (symlink)" | 0/0/0/0/0/0 | 0 |
| v1b | `_traceability.md` là symlink; `05-release` là symlink tới `.secrets` | M3 = N/A (không đọc), M6b "chưa có 05-release/" | 0/0/0/0/0/0 | 0 |
| v2 | Thư mục nguồn `04-qa/reviews` là symlink tới `.secrets/reviews` | M1/M2 N/A (không có file review), "Bỏ qua: 04-qa/reviews (symlink)" | 0/0/0/0/0/0 | 0 |
| v2b | `test-cases/`, `execution/`, `automation/` đều là symlink thư mục | Không đọc gì từ đó | 0/0/0/0/0/0 | 0 |
| v3 | Cả `04-qa` là symlink tới `.secrets/qa2` | Mọi nguồn bị bỏ (symlink), 0 lần mở | 0/0/0/0/**1**/0 — xem m-7 | 0 |
| plink | Gốc dự án truyền qua symlink | Khớp đáp án (gốc được `realpath`) | 0/0/0/0/0/0 | 0 |
| v5 | Bằng chứng trích: `../../.secrets/README.md`, `../../../outside/…`, đường dẫn tuyệt đối vào `.secrets`, `evidence/2026-01-12/../../../../.secrets/README.md`, `.secrets/README.md`, `.SECRETS/README.md` (macOS không phân biệt hoa thường), `evidence/dirlink/README.md` (thư mục symlink), `evidence/dirlink/../2026-01-12/log-001.txt`, thư mục bằng chứng là symlink, `../../../../../../../../etc/hosts.txt` | Mọi đường dẫn vào `.secrets`/symlink/ngoài dự án = **thiếu**, không `stat`; M1–M7 không đổi | 0/0/0/0/0/0 | 0 |
| Đối chứng âm: `collect.py` vòng 1 trên base | — | M1 60.0% 3/5 (rò rỉ) | **1** mở `.secrets/README.md` qua `zz-link.md`, 1 qua symlink, 3 stat cấm | — |

## Chạy thử
- Fixture (bản sao `cp -a`): mặc định và `--since 2026-02-01` khớp `sample-project.expected.md` 100%, gồm "Bỏ qua" đúng 4 mục và M7 "4 trích, 2 thiếu".
- `projects/vending-machine` (0 symlink): exit 0; M1 0.0% 0/70, M2 15.7% 11/70, M3 N/A (tham chiếu 0), M4 N/A, M5 N/A, M6 84.6% 11/13, M6b N/A, M7 0/2 đạt — **trùng baseline**; đầu ra Markdown `diff` với phụ lục `baseline.md` = **0**; `--json` cùng giá trị. Audit: 114 lần mở, 0 ghi, 0 vào `.secrets`/`node_modules`, 0 qua symlink, 0 mạng/tiến trình/xóa/đổi tên. Snapshot `stat` (tên, mtime, ctime, quyền, inode; 156 mục, không vào nội dung `.secrets/`) trước/sau 3 lần chạy (mặc định, `--json`, `--since`): **trùng**.
- Lỗi dùng: thiếu giá trị `--since`, `--since 2026-1-1`, `--bogus`, thư mục không có `04-qa/` → exit 2. Ghi nhận (không phải lỗi): `--since 2026-13-45` được nhận vì chỉ kiểm dạng — vô hại (so chuỗi).
- Không sinh `__pycache__` trong `proposed/`.

## Quét byte
Công cụ riêng của ai-qa (mô tả ở `review.md` AIC-003 vòng 2): toàn thư mục AIC-004 (gồm `.secrets/` giả của fixture, không theo symlink, bỏ `.png`) + AIC-003 (trừ `runs/`, `eval-helpers/`) + `AIC-005/request.md` = 51 file, **0 vi phạm**.

## Lỗi phát hiện
| ID | Mức | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| m-7 | Minor (Nên, không chặn) | `proposed/tools/qa-metrics/collect.py` dòng 676 (`main`), 117 (`os.walk`); `README.md` dòng 21 | Còn 2 chỗ `stat` **siêu dữ liệu** đi theo symlink trước khi `check_path` chặn: (1) `main()` gọi `os.path.isdir(root/04-qa)` — khi `04-qa` là symlink, hook ghi 1 `stat` vào `.secrets/qa2` (v3); (2) `os.walk` dùng `DirEntry.is_dir()` (mặc định theo symlink) nên `stat` đích của symlink trong `automation/` trước khi bị cắt. Không mở, không đọc nội dung, không ảnh hưởng chỉ số hay đầu ra; nhưng README dòng 21 nói "trước khi mở hoặc `stat` bất kỳ đường dẫn nào … kiểm" — hơi quá | Ở `main()` dùng `check_path` (hoặc `os.lstat` + `stat.S_ISDIR`) cho `04-qa`; thay `os.walk` bằng duyệt `os.scandir` với `is_dir(follow_symlinks=False)`; hoặc thêm 1 ý vào README Giới hạn. Làm cùng IN-08 của AIC-005 (dùng lại `check_path`) hoặc AIC sau — không cần vòng 3 |

## Điều kiện triển khai
1. Triển khai **sau** AIC-003 (thứ tự AIC-003 → AIC-004 → AIC-005); `workflow.md`, `changelog.md`, `release-gate/SKILL.md` lấy nguyên bản proposed AIC-004 (đã chứa thay đổi AIC-003).
2. Chép fixture **giữ symlink**: `cp -a` (hoặc `cp -R -P`) `proposed/tools/qa-metrics/` → `tools/qa-metrics/`; sau khi chép `find tools/qa-metrics/fixtures -type l` = 3. Mất symlink → tạo lại bằng 3 lệnh cuối `sample-project.expected.md`.
3. Không chép `runs/` và `eval-helpers/` (thuộc AIC-003, công cụ/bản ghi tạm của eval).
4. Chạy lại ngay sau khi chép: `python3 -I tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project` khớp đáp án (mục "Bỏ qua" có 3 dòng `symlink`); không sinh `__pycache__` trong `tools/`.
5. m-7 ghi vào "Việc tồn / theo dõi" của `request.md` AIC-004 (ai-manager), gợi ý gộp IN-08 của AIC-005.
6. Sau triển khai: ai-qa smoke check (file thật khớp `proposed/`, fixture + `vending-machine` khớp baseline).

## Smoke check sau triển khai
**Kết quả: Đạt** — ai-qa tự kiểm 2026-12-06, không dựa báo cáo ai-developer. Kèm 1 ghi nhận về dữ liệu pilot (không chặn, không phải lỗi triển khai) ở cuối mục.

| Kiểm | Kết quả | Bằng chứng |
|---|---|---|
| File thật khớp `proposed/` | Đạt | `cmp` 11 file ngoài `tools/`: 9 trùng byte (`ai-qa.md`, 3 skill, `ai-evals/README.md`, `workflow.md`, `changelog.md`, `baseline.md`, `log.md`). 2 file khác **chỉ** ở ô ngày bắt đầu (điều kiện 5): `pilots/README.md` dòng 10 "2026-12-06 (hạn 30 ngày: 2027-01-05)"; `pilots/qa-vending-machine/README.md` dòng 11 "2026-12-06 (ngày AIC-004 `Deployed`; …); hạn 30 ngày: 2027-01-05" — hợp lệ, ngày + 30 đúng |
| `tools/qa-metrics/` | Đạt | `diff -r --no-dereference` với `proposed/tools/qa-metrics/` = rỗng; 22 file thường mỗi bên; `find tools/qa-metrics/fixtures -type l` = **3**, đích trùng proposed (`../../.secrets`, `../../.secrets/README.md`, `../../../../.secrets/README.md`) |
| Fixture | Đạt | `python3 -I -B tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project` exit 0: M1 40.0% 2/5, M2 40.0% 2/5, M3 4 [2, 3, 4, 5], M4 33.3% 1/3 (quarantine 1, loại TC-LOG-004), M5 N/A, M6 66.7% 2/3, M6b N/A, M7 2/3 (4 trích, 2 thiếu); "Bỏ qua" đúng 4 mục, 3 dòng `symlink`. `--since 2026-02-01`: M1 1/2, M2 0/2, M3 0 — khớp `sample-project.expected.md` 100%. Snapshot `stat` `tools/qa-metrics/` trước/sau trùng; 0 `__pycache__` mới trong `tools/` |
| `projects/vending-machine` | Đạt | exit 0 (cả `--json`): M1 0.0% 0/70, M2 15.7% 11/70, M3 N/A (tham chiếu 0), M4 N/A, M5 N/A, M6 84.6% 11/13, M6b N/A, M7 0/2 đạt (1 N/A); `--since 2026-12-06`: M1 0/57, M2 11/57 — **mọi giá trị khớp baseline**. `diff` đầu ra với phụ lục `baseline.md`: chỉ 2 dòng chú thích (M7 "4 file khác" thay vì 3; danh sách "File thực thi đã đọc" thêm `restore-log.md`) — xem ghi nhận dưới. Snapshot `stat` (tên, mtime, ctime, kích thước, quyền, inode; 160 mục, không vào nội dung `.secrets/`) trước/sau 2 lần chạy: **trùng** — công cụ không ghi gì; dự án 0 symlink |
| Grep / đồng bộ | Đạt | Không có `runs/`, `eval-helpers/` ngoài `office/ai-changes/`; `node_modules/` ngoài đó chỉ là fixture có chủ đích + virtualenv sẵn có `tools/media/`. AIR-007 trỏ AIC-004; `office/ai-changes/README.md` có dòng AIC-004 |
| Frontmatter | Đạt | `ai-qa.md`: `name: ai-qa`, `tools: Read, Write, Edit, Glob, Grep, Bash`, `model: opus` (không đổi); `tc-review`, `feature-flow`, `release-gate`: frontmatter không đổi (hunk chỉ ở thân) |
| Bảng gate `workflow.md` mục 2 | Đạt | Dòng 1–67 trùng bản trước triển khai; hunk AIC-004 chỉ ở cây thư mục (dòng 205, 207–210) |
| Quét byte file thật mới/sửa | Đạt — 0 | 44 file (AIC-003 + AIC-004, gồm `tools/qa-metrics/**` và `.secrets/` giả của fixture, không theo symlink): 0 vi phạm |
| Tên file/thư mục có ký tự xuống dòng/điều khiển | Đạt — 0 | Toàn văn phòng (trừ virtualenv `tools/media/`): 0; `.claude/` không còn thư mục rỗng |

### Ghi nhận dữ liệu pilot (không chặn; khuyến nghị, ai-qa không sửa file thật)
1. **`restore-log.md` (17:19)**: là nhật ký cấu hình/hoàn nguyên theo Q-06 của dự án, không phải run hay bug. Công cụ đọc nó như file thực thi nhưng không có dòng nào thành "phát hiện" M6 (vẫn 13) và không phải `run-*.md` → **không đổi giá trị M1–M7, baseline vẫn hợp lệ**; chỉ đổi chú thích M7 (3 → 4 "file khác") và dòng "File thực thi đã đọc". Không cần chốt lại baseline.
2. **Hoạt động dự án ngay sau baseline cùng ngày (quan trọng hơn)**: ngoài `restore-log.md`, phòng QA còn tạo/sửa `04-qa/bugs/bug-list.md` (17:18, 14 bug BUG-001…BUG-014), `plan.md`, `open-questions.md` (17:18), `execution/assessment-report.md` (17:05). Theo quyết định chủ văn phòng **Q-05 của dự án** (đã chốt 2026-12-06), bug ghi vào **một file duy nhất** `04-qa/bugs/bug-list.md` thay vì `BUG-*.md`. Hệ quả cho pilot: (a) M7 kiểm 2 ("bug theo `bug-report.md`, `BUG-*.md`") sẽ luôn "Không" do quyết định của chủ văn phòng, không phải do quy trình QA; (b) M6 chỉ đọc `bugs/BUG-*.md` nên **không thấy** 14 bug trong `bug-list.md` — các lần đo sau có thể lệch nếu phát hiện mới chỉ nằm trong `bug-list.md`. Giá trị baseline không đổi.
3. **Khuyến nghị**:
   - Điều phối viên/ai-qa ghi 1 dòng ghi chú vào `office/ai-evals/pilots/qa-vending-machine/log.md` (Skill "—", Bước "ghi chú dữ liệu"): "2026-12-06 17:05–17:19, sau khi chốt baseline: dự án thêm `execution/restore-log.md` (Q-06), `bugs/bug-list.md` (Q-05 dự án: một file bug duy nhất), sửa `assessment-report.md`; M1–M7 công cụ không đổi; M7 chú thích 3 → 4 file". Không ghi vào bảng M8 như một bước QA (không có thời gian/vòng đo được).
   - Báo cáo kết thúc `report-<ngày>.md`: M7 kiểm 2 chấm theo quyết định Q-05 của dự án (ghi rõ là điều chỉnh tay, file, lý do — đúng quy tắc README pilot); M6 nêu kèm số bug trong `bug-list.md` như một cách đếm độ nhạy, tách khỏi số của công cụ.
   - Nếu muốn công cụ tự đọc `bugs/*.md` dạng bảng (đổi quy tắc đếm M6/M7) → phải qua AIC (có thể gộp AIC-005 hoặc AIC riêng), chạy lại baseline với quy tắc mới để giữ so sánh được.

Cho phép ghi trạng thái **Deployed — smoke check đạt**.

---

# Review AIC-004 — Vòng 1

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | Changes Requested |

Tóm tắt: công cụ chạy đúng, chỉ đọc, fixture khớp đáp án 8/8, baseline M1/M2/M6/M7 được ai-qa đếm lại độc lập khớp 100%. Còn **2 lỗi Major**: M-1 công cụ vẫn đọc nội dung `.secrets/` qua symlink (trái AC3 "bỏ qua `.secrets/`"); M-2 baseline M6 chưa ghi độ nhạy của quy tắc đếm (số thay đổi 84.6% → 64–69% tùy cách đơn vị hóa "phát hiện") — phải ghi trước khi baseline có hiệu lực. Không có eval agent (AIC không đổi hành vi agent ngoài 1 ý của `ai-qa` và 1 dòng ghi nhật ký trong 3 skill).

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Không đạt (AC3 — M-1; AC2 cần bổ sung — M-2) | Chi tiết bảng dưới |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | `ai-qa.md` frontmatter không đổi (`tools: Read, Write, Edit, Glob, Grep, Bash`, `model: opus`); 3 skill frontmatter không đổi |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | Grep `pilots`, `qa-metrics` ngoài `ai-changes/`, `tools/` = 0 (file mới); `CLAUDE.md` quy tắc 9 đã có "công cụ nội bộ"; `office-3d.html` không liệt kê `tools/` |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt (trừ M-1) | Bảng gate `workflow.md` dòng 37–48 và dòng 1–67 trùng file thật; không đụng `.claude/settings*.json`; skill chỉ thêm dòng (diff `a`); `projects/vending-machine` không đổi |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | ai-qa tự chạy `python3 -I` trên dự án thật và fixture (exit 0), lỗi dùng exit 2, `--json` hợp lệ |
| 6 | AI eval | Không áp dụng | Không đổi hành vi agent sinh sản phẩm; kiểm công cụ bằng fixture có đáp án viết trước |

## Kiểm diff và thứ tự dựng file
- File chung dựng trên `proposed/` AIC-003: `diff` AIC-003 ↔ AIC-004 chỉ còn hunk AIC-004 — `workflow.md` 204a205, 205a207,209; `changelog.md` 16a17; `release-gate/SKILL.md` 14a15. **Triển khai bắt buộc AIC-003 → AIC-004 → AIC-005.** Sửa M-1/M-2 không đụng file chung.
- File dựng từ file thật: `tc-review/SKILL.md` 15a16, `feature-flow/SKILL.md` 40a41, `ai-qa.md` 27a28, `ai-evals/README.md` 11a12,13 — chỉ thêm.
- Dòng pilot trong 3 skill dùng cùng câu của Yêu cầu 5; `feature-flow` đặt ở mục "Báo cáo" kèm "bước 3 ghi qua `tc-review`" — chấp nhận (không chen vào luồng bước, tránh ghi trùng).

## Kiểm `tools/qa-metrics/collect.py` (đọc toàn bộ 547 dòng)
- Import chỉ `json`, `os`, `re`, `sys`; không socket/subprocess/`os.system`; mọi `open` ở chế độ `"r"`; không xóa/đổi tên/ghi.
- ai-qa chạy dưới audit hook riêng (`sys.addaudithook`, scratchpad): dự án thật và fixture — 0 lần mở ghi, 0 lần mở đường dẫn chứa `.secrets`/`node_modules`/`credential`, 0 sự kiện mạng/tiến trình con/xóa/đổi tên.
- Snapshot `stat` (mtime, kích thước, đường dẫn; 157 mục, không đi vào nội dung `.secrets/`) của `projects/vending-machine` trước/sau mọi lần chạy: trùng. Fixture trước/sau: trùng. Không sinh `__pycache__`.
- **Lỗ hổng (M-1)**: `list_files` dùng `os.listdir` + `os.path.isfile`, `safe_join` chỉ kiểm tên thành phần đường dẫn — **không kiểm symlink/realpath**. Thử trên bản sao fixture ở scratchpad: thêm `04-qa/reviews/zz-review.md` là symlink tới `../../.secrets/README.md` → công cụ đọc nội dung `.secrets/` (M1 đổi 2/5 → 3/5); audit hook theo tên đường dẫn **không** bắt được (đường dẫn mở là tên symlink) — cách kiểm chứng trong dev-notes/README có cùng điểm mù. Kiểm tồn tại bằng chứng (dòng 431–441) cũng `stat` được đường dẫn trong `.secrets/` (chỉ tồn tại, không đọc nội dung).
- Chạy trên fixture: M1 40.0% 2/5, M2 40.0% 2/5, M3 4 [2, 3, 4, 5], M4 33.3% 1/3 + 1 quarantine, M5 N/A, M6 66.7% 2/3, M6b N/A, M7 2/3 — **8/8 khớp** `sample-project.expected.md`.

## Đếm lại độc lập (AC2) — `projects/vending-machine`, dữ liệu 2026-12-06
| Mã | Baseline (công cụ) | ai-qa đếm tay | Cách đếm | Khớp |
|---|---|---|---|---|
| M1 | 0.0% (0/70) | 0/70 | Grep `changes requested` (không phân biệt hoa thường) trong 2 file review = 0; trạng thái 108 TC: 30 `Approved —`, 37 `Approved (lead)`, 41 `In Review`, 0 `Changes Requested` | Có |
| M2 | 15.7% (11/70) | 11/70 | `lead-review.md` dòng 48–52 và 77–82 có "Đã sửa/Đã thêm": TYP-004, TYP-005, SUP-005, SIN-017, SOUT-007, SOUT-014, SCOPE-003, SIN-021, SOUT-009, STK-003, STK-005 = 11; đối chiếu dòng 191 (Lịch sử) liệt kê đúng 11 TC + 3 file không phải TC. `manager-review.md` "Đã cập nhật" ở dòng 36 là `test-plan.md`, không phải TC. Mẫu: 67 (30 + 37) + 3 TC `In Review` bị sửa = 70. Quy tắc "chỉ ô đầu" không làm đổi kết quả ở dữ liệu này | Có |
| M6 | 84.6% (11/13) | 11/13 | Đọc `execution/results.md` dòng 4–46 theo quy tắc ô Kết quả: phát hiện ở dòng 7, 14, 15, 19, 20, 21, 27, 28, 29, 30, 33, 42, 45 = 13; trong TC `Approved`: dòng 21 (TC-SOUT-007), 33 (TC-SOUT-016) → ngoài 11. TC-RET-004 (dòng 29) là `Approved (lead)` | Có |
| M7 | 0/2 đạt (1 N/A) | 0/2 | Glob `04-qa/execution/run-*.md` = 0 (có 3 file khác), `04-qa/bugs/` không tồn tại; bằng chứng N/A | Có |
| M3, M4, M5, M6b | N/A | N/A | Không có `## Tự kiểm` trong `_traceability.md`; không có `04-qa/automation/`; AIC-005 chưa có; không có `05-release/`. M3 tham chiếu: 9 dòng Must/Should (lead 77–84: 8, manager 45: 1), 0 khớp từ khóa — khớp | Có |

**Độ nhạy M6 (ai-qa đếm tay, để ghi vào baseline — M-2)**:
- Quy tắc hiện tại **không** đếm dòng có Kết quả `PASS (…)` dù cột Ghi chú nêu lỗi có mức độ: dòng 8 (TC-SIN-004, một item không thêm 2 lần vào phiếu — B-06 Medium), 35 (TC-SOUT-015, thiếu validation tại ô — Low), 44 (TC-SCOPE-003, thiếu route guard — O-21 hạ xuống Medium); cả 3 TC `Approved`. Nếu đếm: **11/16 = 68.8%**.
- Quy tắc đếm theo **dòng**, nên một phát hiện ghi ở 2 dòng bị đếm 2 lần (dòng 19 và 42 cùng là "dòng nháp lạ" = B-10; dòng 7 và 14 cùng thuộc B-12; dòng 29 và 30 cùng thuộc B-02), và phát hiện chỉ có trong `assessment-report.md` (B-07, B-08, B-13) không được đếm.
- Đơn vị hóa theo danh sách đã khử trùng B-01…B-14 (`assessment-report.md:22–37`, ánh xạ TC bằng tay): trong TC `Approved` = B-01 (SOUT-016), B-04 (SOUT-007/027), B-05 (SCOPE-003), B-06 (SIN-004), B-11 (SOUT-015) = 5; ngoài = 9 → **9/14 = 64.3%**.
- Kết luận: giữ quy tắc công cụ làm số chính (cơ học, tái lập được, cùng quy tắc cho lần đo sau), nhưng baseline phải ghi rõ khoảng 64–85% tùy cách đơn vị hóa để báo cáo kết thúc không diễn giải M6 giảm do đổi **định dạng ghi** (từ bảng `results.md` sang `BUG-*.md` khử trùng) thành "ít bug lọt hơn".

## Quyết định các quy tắc đếm (chốt trước khi baseline có hiệu lực)
| Quy tắc | Quyết định | Lý do |
|---|---|---|
| M2 chỉ lấy ID ở **ô đầu** dòng bảng | **Chấp nhận** | Template `tc-review.md` có cột đầu là `TC`; đếm lại theo cách khác (mọi ô, dòng 191) cho cùng 11 TC — không thiên lệch ở baseline |
| M6 chỉ đếm bảng có cột `Kết quả`; **không** đếm B-01…B-14 của `assessment-report.md` | **Chấp nhận có điều kiện** (M-2) | Tránh đếm trùng và tránh ánh xạ TC bằng suy diễn; điều kiện: ghi độ nhạy (68.8% khi đếm dòng PASS có lỗi; 64.3% theo B-list) và danh sách dòng bị loại vào `baseline.md` + mục Giới hạn của README công cụ |
| `Approved (lead)` coi là **chưa** Approved | **Chấp nhận** | `tc-review` chỉ đặt `Approved` sau vòng 2; `qa-manual-tester` chỉ chạy TC `Approved` — TC-RET-004 chạy "mở rộng" ngoài smoke set đúng là ngoài TC Approved. Không đổi về sau để giữ so sánh |
| M3 bảng từ khóa cố định | **Chấp nhận** | Baseline M3 = N/A nên rủi ro so sánh thấp; tái lập được. Nên (m-5): in cả các dòng Must/Should **không** khớp từ khóa để ai-qa rà tay |
| `tools/media/` trong khối `tools/` của `workflow.md` | **Nên thêm** (m-6) | `tools/media/` (`.venv-img`, `.venv-tts` cho Tầng 2) đang tồn tại, Grep không có tài liệu nào nhắc; khối `tools/` mới ghi chung "Python 3 thư viện chuẩn" là sai với `media/`. Thêm 1 dòng và chuyển cụm "thư viện chuẩn" xuống dòng `qa-metrics/` — vẫn một khối `tools/` duy nhất, AIC-005 thêm `qa-guard/` vào đó |

## Tiêu chí chấp nhận
| AC | Kết quả | Bằng chứng |
|---|---|---|
| AC1 | Đạt | `pilots/qa-vending-machine/README.md` bảng M1–M8 trùng nguyên văn request; phạm vi, điều kiện kết thúc như Yêu cầu 6 |
| AC2 | Đạt khi sửa M-2 | Giá trị + bằng chứng file:dòng cho M1–M8, N/A có lý do; ai-qa đếm lại M1, M2, M6, M7 (+ M3 tham chiếu) khớp 100% |
| AC3 | Không đạt (M-1) | exit 0, in M1–M7, khớp baseline; fixture 8/8; chỉ thư viện chuẩn; không ghi `projects/`; **nhưng** đọc được `.secrets/` qua symlink |
| AC4 | Đạt | `tools/qa-metrics/README.md`: cách chạy, đầu vào/ra, quy tắc đếm, giới hạn (đếm thủ công khi định dạng khác chuẩn) |
| AC5 | Đạt | 3 skill, mỗi file đúng 1 dòng thêm |
| AC6 | Đạt | `pilots/README.md` (dự án, AIC, ngày bắt đầu điền khi triển khai, điều kiện kết thúc, trạng thái); `ai-evals/README.md` dòng 12–13 |
| AC7 | Đạt | `workflow.md` 205, 207–209; một khối `tools/`; gate trùng |
| AC8 | Đạt | Snapshot trước/sau trùng |
| AC9 | Đạt | `changelog.md` dòng 17; AIR-007 trỏ AIC-004 |
| AC10 | Đạt | Script riêng của ai-qa trên toàn bộ `proposed/` (gồm `.secrets/`, `node_modules/`, `.png` của fixture): 32 file, 0 vi phạm; `scan_bytes.py`: 35 file (gồm file AIC-003), 0 vi phạm |

## Lỗi phát hiện
| ID | Mức (Major/Minor) | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| M-1 | Major (**Bắt buộc**) | `proposed/tools/qa-metrics/collect.py` dòng 60–96 (`safe_join`, `list_files`), 289–291 (`_traceability.md`), 386–388 (`automation/`), 431–441 (kiểm bằng chứng); `README.md` dòng 18–19 | Symlink trong thư mục nguồn (hoặc thư mục nguồn là symlink) dẫn vào `.secrets/` được đọc; audit theo tên đường dẫn không phát hiện | Thêm hàm kiểm: bỏ qua mọi đường dẫn mà `os.path.islink()` đúng ở file hoặc bất kỳ thư mục cha nào trong dự án, **hoặc** so `os.path.realpath(p)` phải nằm trong `realpath(root)` và không có thành phần thuộc `SKIP_DIRS`/khớp `SECRET_NAME_RE`; áp cho mọi chỗ mở/`stat` (gồm ứng viên bằng chứng). Liệt kê symlink bị bỏ qua ở mục "Bỏ qua". Thêm vào fixture một symlink (tạo bằng lệnh trong README phần Kiểm thử, hoặc file symlink tương đối `04-qa/reviews/zz-link.md -> ../../.secrets/README.md`) và cập nhật đáp án (M1 vẫn 2/5). README mục An toàn: ghi "không theo symlink" và kiểm chứng bằng audit trên `realpath` |
| M-2 | Major (**Bắt buộc**) | `proposed/office/ai-evals/pilots/qa-vending-machine/baseline.md` dòng 19 (M6) và mục "Ghi chú quan sát"; `proposed/tools/qa-metrics/README.md` mục Giới hạn (dòng 56–61) | Baseline M6 chưa ghi độ nhạy: dòng `PASS (…)` có lỗi không đếm, đếm theo dòng nên trùng/sót, khác B-list | Thêm vào ô bằng chứng M6 (hoặc đoạn "Độ nhạy M6" ngay dưới bảng): dòng bị loại 8, 35, 44 (TC Approved) → 11/16 = 68.8%; dòng trùng 19↔42, 7↔14, 29↔30; theo B-list khử trùng 9/14 = 64.3% (ánh xạ ở review này); câu "số chính là số công cụ; báo cáo kết thúc so cùng quy tắc và nêu cả khoảng độ nhạy". README Giới hạn thêm 1 ý: "M6 đếm theo dòng/file, không khử trùng; dòng Kết quả `Pass…` có ghi lỗi trong Ghi chú không được đếm" |
| m-3 | Minor (Nên) | `proposed/tools/qa-metrics/collect.py` dòng 358–363; README dòng 42 | M4 lấy mẫu số từ mọi dòng `Pass/Fail/Skipped` của `run-*.md` — run thủ công của `qa-manual-tester` cũng ghi vào `run-*.md` → mẫu số lẫn TC thủ công, flaky rate bị kéo thấp | Giới hạn mẫu số vào TC có ID trong tên test của `04-qa/automation/**/*.spec.ts` (Grep `test(\s*['"]TC-`), hoặc ghi giới hạn này trong README. Baseline M4 = N/A nên không ảnh hưởng tính so sánh |
| m-4 | Minor (Nên) | `collect.py`; `pilots/qa-vending-machine/README.md` dòng 33 | Lọc đợt M1–M3 (file review có ngày ≥ ngày bắt đầu) đang làm tay; mẫu số theo trạng thái hiện tại sẽ lẫn 70 TC baseline | Thêm `--since YYYY-MM-DD` (lọc file review theo ngày trong tên, TC theo ID xuất hiện trong các file đó) trước khi viết `report-<ngày>.md`; có thể làm ở AIC sau |
| m-5 | Minor (Nên) | `collect.py` dòng 501–504 | Chi tiết M3 chỉ in dòng khớp từ khóa | In cả dòng Must/Should không khớp (`→ TK?`) để ai-qa rà tay |
| m-6 | Minor (Nên) | `proposed/office/workflow.md` dòng 207–209 | Khối `tools/` bỏ sót `tools/media/` và ghi "Python 3 thư viện chuẩn" cho cả khối | Dòng 207: `tools/   # công cụ nội bộ do Phòng AI sở hữu (thêm/sửa qua /ai-change)`; thêm `├── media/   # môi trường Python (.venv-img, .venv-tts) cho ai-video-producer (Tầng 2)`; dòng `qa-metrics/` thêm "Python 3 thư viện chuẩn, chạy python3 -I". AIC-005 dựng trên bản này |

## Đã kiểm, không cần sửa (xác minh mục của request)
`projects/vending-machine/**` (chỉ đọc, snapshot trùng); `office/templates/tc-review.md`, `execution-run.md`, `bug-report.md` (không đổi — M8 ở `log.md`); `CLAUDE.md`; `office-3d.html`; `.claude/settings.local.json`. Quan sát cho phòng QA (thực thi do Điều phối viên chạy thay `qa-manual-tester`, không có `run-<ngày>.md`/`BUG-*.md`, lead sửa trực tiếp TC) đúng là số liệu baseline, không sửa hộ.

## Smoke check sau triển khai
Xem mục "Smoke check sau triển khai" của Vòng 2 ở đầu file (Đạt, 2026-12-06).

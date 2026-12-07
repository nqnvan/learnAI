# Dev notes — AIC-004 (vòng 1; vòng 2 ở cuối file)

- **Người làm**: ai-developer | **Ngày**: 2026-12-06
- **Nền (file dùng chung)**: `office/workflow.md`, `office/changelog.md`, `.claude/skills/release-gate/SKILL.md` được **dựng trên `proposed/` của AIC-003** (chép nguyên bản AIC-003 rồi thêm hunk AIC-004) → diff AIC-003 ↔ AIC-004 chỉ còn hunk của AIC-004 (bảng dưới). Các file còn lại dựng từ file thật. Thứ tự triển khai bắt buộc: **AIC-003 → AIC-004 → AIC-005**. Nếu AIC-003 bị hoãn/hủy thì 3 file chung phải dựng lại từ file thật (bỏ hunk AIC-003). **AIC-005** dựng `tc-review/SKILL.md`, `feature-flow/SKILL.md`, `workflow.md` (thêm `qa-guard/` vào khối `tools/` đã có — không thêm khối `tools/` thứ hai), `changelog.md` trên bản proposed này.
- Không sửa gì trong `projects/`; không tạo/sửa `.claude/settings*.json`; không đổi `tools`/`model` của agent; bảng gate `workflow.md` mục 2 không đổi.

## Thay đổi từng file (`proposed/`, giữ đường dẫn gốc)
| File | Thay đổi | Ghi chú |
|---|---|---|
| `tools/qa-metrics/collect.py` (mới) | Công cụ thu thập M1–M7, chỉ đọc; Python 3, chỉ `json`, `os`, `re`, `sys`; `--json` tùy chọn; exit 0/2 | Quy tắc đếm cố định (mục README "Quy tắc đếm") |
| `tools/qa-metrics/README.md` (mới) | Cách chạy, đầu vào/đầu ra, an toàn chỉ đọc, **quy tắc đếm từng chỉ số**, giới hạn (định dạng khác chuẩn → `ai-qa` đếm thủ công, ghi riêng), cách kiểm bằng fixture | AC4 |
| `tools/qa-metrics/fixtures/sample-project/` (mới, 17 file) + `fixtures/sample-project.expected.md` | Dự án giả 6 TC, 2 review (1 file tên giống credentials phải bị bỏ qua), `.secrets/README.md` (không được đọc), run theo template có 3 bằng chứng (1 thiếu), 2 BUG, spec có annotation `quarantine`, `node_modules/` giả có chữ "quarantine" (phải bỏ qua). Đáp án viết **trước** lần chạy đầu | AC3. Fixture không chứa bí mật thật |
| `office/ai-evals/pilots/README.md` (mới) | Quy tắc ghi nhật ký cho Điều phối viên; bảng pilot đang chạy (dự án, AIC, ngày bắt đầu, điều kiện kết thúc, trạng thái) + bảng pilot đã kết thúc | AC6. Ô "Ngày bắt đầu" ghi "Ngày AIC-004 Deployed (ai-developer điền khi triển khai)" |
| `office/ai-evals/pilots/qa-vending-machine/README.md` (mới) | Mục tiêu; phạm vi (dự án, chủ trì, bắt đầu, **điều kiện kết thúc** như Yêu cầu 6, đầu ra, không làm); **bảng 8 chỉ số M1–M8 chép nguyên văn mã/công thức/nguồn từ request**; cách đo; giả định Q-01…Q-05 | AC1 |
| `office/ai-evals/pilots/qa-vending-machine/baseline.md` (mới) | M1–M8 + bằng chứng file:dòng/lệnh từng giá trị; ghi chú quan sát cho phòng QA; cách đếm lại độc lập cho ai-qa; phụ lục đầu ra công cụ nguyên văn | AC2 |
| `office/ai-evals/pilots/qa-vending-machine/log.md` (mới) | Hướng dẫn cột + bảng nhật ký M8; 1 dòng baseline dựng lại từ file | Yêu cầu 4 |
| `office/ai-evals/README.md` | Dòng 12–13: đoạn nhắc `pilots/` và `tools/qa-metrics/` | AC6 |
| `.claude/skills/tc-review/SKILL.md` | Dòng 16: sub-bullet dưới bước 4 "Pilot: Nếu dự án có trong `office/ai-evals/pilots/README.md` (đang pilot) → Điều phối viên ghi một dòng vào `log.md` của pilot (bước, bắt đầu/kết thúc, số vòng, số subagent, chi phí nếu có)." | AC5 — diff vs thật: `15a16` (chỉ thêm) |
| `.claude/skills/feature-flow/SKILL.md` | Dòng 41: bullet trong mục "Báo cáo" — "Pilot (bước 3, 5): <cùng câu>. Bước 3 ghi qua `tc-review` (không ghi trùng)." | AC5 — diff vs thật: `40a41` |
| `.claude/skills/release-gate/SKILL.md` | Dòng 15: sub-bullet dưới bước 3 "Pilot: <cùng câu>" | AC5 — diff vs AIC-003: `14a15`; vs thật: `11c11` (AIC-003) + `14a15` |
| `.claude/agents/ai-qa.md` | Dòng 28 (Nguyên tắc) thêm 1 ý: đo pilot bằng `collect.py`, viết `report-<ngày>.md`, kết luận giữ/chỉnh/bỏ rule. Frontmatter `tools: Read, Write, Edit, Glob, Grep, Bash`, `model: opus` không đổi | Request: "dự kiến thêm 1 ý" |
| `office/workflow.md` | Mục 3d cây `office/` dòng 205: `ai-evals/pilots/<pilot>/`; dòng 207–209: khối `tools/` (công cụ nội bộ do Phòng AI sở hữu) với `qa-metrics/` — **một khối `tools/` duy nhất**, AIC-005 thêm `qa-guard/` vào khối này | AC7 — diff vs AIC-003: `204a205`, `205a207,209`; dòng 1–67 trùng file thật |
| `office/changelog.md` | Dòng 17: AIC-004 (sau dòng 16 AIC-003) | AC9 |

**Đã kiểm, không sửa** (đúng request): `projects/vending-machine/**`; `office/templates/tc-review.md`, `execution-run.md`, `bug-report.md` (M8 ghi ở `log.md`); `CLAUDE.md` (quy tắc 9 đã có "công cụ nội bộ"); `office/office-3d.html` (Grep "tools/" = 0); `.secrets/`, `.claude/settings.local.json`. `office/ai-research/README.md` AIR-007 đã trỏ AIC-004 (ai-manager điền).

## Số liệu baseline (2026-12-06, `projects/vending-machine`)
| Mã | Baseline | Ghi chú |
|---|---|---|
| M1 | **0.0%** (0/70) | Không TC nào bị trả review; 0 "Changes Requested" trong 2 file review |
| M2 | **15.7%** (11/70) | Lead sửa trực tiếp 11 TC (khớp "sửa nội dung 14 file" = 11 TC + 3 file dữ liệu/README ở `lead-review.md:191`); riêng 67 TC P1: 8/67 = 11.9% |
| M3 | **N/A** | `_traceability.md` không có `## Tự kiểm` (TC viết trước AIC-001); tham chiếu cùng quy tắc từ khóa: 0/9 dòng Must/Should |
| M4, M5 | **N/A** | Chưa có `04-qa/automation/`; M5 chờ AIC-005 |
| M6 | **84.6%** (11/13) | 13 phát hiện trong `execution/results.md`; chỉ 2 trỏ TC `Approved` (SOUT-007, SOUT-016); 0 file BUG |
| M6b | **N/A** | Chưa có `05-release/` |
| M7 | **0/2 đạt** (1 N/A) | Không có `run-<ngày>.md`, không có `BUG-*.md` (13 phát hiện / 14 mục B-xx); bằng chứng N/A |
| M8 | **Một phần** | Số vòng có (viết 1, review 1: 1, review 2: 1, thực thi 1 đợt thủ công do Điều phối viên chạy); thời gian/subagent/chi phí N/A |

## Ánh xạ tiêu chí chấp nhận
| AC | Nơi đáp ứng | Trạng thái |
|---|---|---|
| AC1 | `pilots/qa-vending-machine/README.md` mục "Bộ chỉ số" (8 dòng, nguyên văn request) + mục "Phạm vi" | Xong |
| AC2 | `baseline.md` bảng giá trị + bằng chứng file:dòng; N/A có lý do; mục "Cách đếm lại độc lập" (M1, M2, M6, M7) | Xong — **chờ ai-qa đếm lại ≥ 3 chỉ số** |
| AC3 | `collect.py`: exit 0 trên `projects/vending-machine`, in M1–M7, khớp `baseline.md` (phụ lục nguyên văn); fixture khớp đáp án 100%; chỉ thư viện chuẩn; không ghi file trong `projects/` (mtime/danh sách trước–sau trùng); bỏ qua `.secrets/` (audit hook: 0 lần mở) | Xong (chi tiết dưới) |
| AC4 | `tools/qa-metrics/README.md` | Xong |
| AC5 | 3 skill, mỗi file đúng 1 dòng thêm (diff chỉ `a`) | Xong |
| AC6 | `pilots/README.md`; `ai-evals/README.md` dòng 12–13 | Xong |
| AC7 | `workflow.md` dòng 205, 207–209; gate dòng 37–48 trùng | Xong |
| AC8 | Không file nào trong `projects/vending-machine/` bị sửa | Xong — so snapshot đầu phiên ↔ cuối phiên: trùng |
| AC9 | `changelog.md` dòng 17; AIR-007 đã có | Xong |
| AC10 | Quét byte mọi file đề xuất | Xong — 0 vi phạm |

## Tự kiểm
**1. Chạy trên dự án thật** (`python3 -I`, từ gốc văn phòng):
```
$ python3 -I office/ai-changes/AIC-004-qa-pilot-metrics-vending-machine/proposed/tools/qa-metrics/collect.py projects/vending-machine
| M1 | … | 0.0% | 0 / 70 |   | M2 | … | 15.7% | 11 / 70 |   | M3 | N/A (tham chiếu 0) |
| M4 | N/A |   | M5 | N/A |   | M6 | 84.6% | 11 / 13 |   | M6b | N/A |   | M7 | 0/2 đạt |
exit=0
```
Đầu ra đầy đủ: phụ lục của `baseline.md`. Kết quả M2 và M6 đã đối chiếu tay với `lead-review.md` (dòng 48–52, 77–84, 191) và `results.md` (từng dòng 2–46) trước khi chốt.

**2. Không ghi vào dự án / không đọc `.secrets/`**:
- Snapshot `stat` (mtime, kích thước, đường dẫn) của `projects/vending-machine` — 157 mục, **không** đi vào nội dung `.secrets/` (chỉ mtime thư mục) — trước lần chạy đầu và cuối phiên (sau 3 lần chạy): `diff` rỗng.
- Audit hook Python (`sys.addaudithook`, script ở scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aic3/audit_run.py`) khi chạy trên dự án thật: 114 lần mở file trong dự án, **0** lần mở ở chế độ ghi, **0** lần mở file trong `.secrets/`/`node_modules/`/tên chứa "credential", **0** sự kiện socket/subprocess/xóa/đổi tên. Trên fixture: 16 lần mở, cũng 0/0/0.
- `grep "^import\|^from" collect.py` → chỉ `json`, `os`, `re`, `sys`.

**3. Fixture** (`python3 -I tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project`): đáp án viết trước (`sample-project.expected.md`) ↔ kết quả: M1 40.0% 2/5 ✓, M2 40.0% 2/5 ✓, M3 4 + Tự kiểm sai 4 tiêu chí [2, 3, 4, 5] ✓, M4 33.3% 1/3 + 1 annotation `quarantine` (file trong `node_modules/` bị bỏ qua) ✓, M5 N/A ✓, M6 66.7% 2/3 (BUG-001 không đếm trùng với dòng run) ✓, M6b N/A ✓, M7 2/3 đạt (thiếu `trace-003.zip`) ✓ — **8/8 khớp**. `reviews/credentials-review.md` được liệt kê ở "Bỏ qua"; dòng `.secrets/README.md` (nếu bị đọc sẽ làm M1 thành 3) không ảnh hưởng. Snapshot fixture trước/sau: trùng.

**4. Lỗi dùng**: không đối số → exit 2 + cách dùng; thư mục không có `04-qa/` → exit 2.

**5. Diff**: skill chỉ có dòng thêm (`15a16`, `40a41`, `14a15` so với nền); `ai-qa.md` `27a28`; `workflow.md` dòng 1–67 trùng file thật (bảng gate dòng 37–48 trùng). `__pycache__` do `py_compile` đã xóa khỏi `proposed/`.

### Quét byte (AC10)
```
$ python3 -I /private/tmp/claude-501/s/580294641584/scratchpad/aic3/scan_bytes.py AIC-004-qa-pilot-metrics-vending-machine/proposed
Tổng: 29 file quét, 0 file vi phạm, 0 vi phạm, 1 file nhị phân bỏ qua
$ python3 -I …/scan_bytes.py <fixture>/.secrets/README.md <fixture>/…/shot-002.png <fixture>/04-qa/automation/node_modules/fake/index.ts
Tổng: 2 file quét, 0 file vi phạm, 0 vi phạm, 1 file nhị phân bỏ qua
```
(Công cụ quét bỏ qua thư mục `.secrets/`, `node_modules/` và đuôi `.png` → quét riêng 3 file đó; `shot-002.png` thực chất là file chữ của fixture, kiểm theo byte ở dưới.) Kiểm chéo theo byte trên toàn bộ `proposed/` của AIC-003 + AIC-004 + `eval-helpers/` (gồm cả `.secrets/` fixture, `.png`): 63 file, **0** chuỗi UTF-8 của ký tự cấm, **0** byte ≥ 0xF0 (ngoài BMP). Công cụ quét: `office/ai-changes/AIC-003-qa-followups-aic001-002/eval-helpers/scan_bytes.py` (bản sao trong scratchpad).

## Rủi ro / điểm ai-qa cần chú ý
1. **Quy tắc đếm là lựa chọn của ai-developer** (request yêu cầu "không để diễn giải tự do" nhưng không cố định cách nhận dòng): M2 chỉ lấy ID ở **ô đầu** của dòng bảng có "Đã sửa/Đã thêm…"; M6 chỉ đếm bảng có cột `Kết quả` (loại bảng B-xx của `assessment-report.md` để tránh đếm trùng) và coi `Approved (lead)` là chưa Approved; M3 dùng bảng từ khóa. Ai-qa xem có chấp nhận các lựa chọn này — đổi quy tắc sau khi chốt baseline sẽ làm mất tính so sánh.
2. **M6 = 84.6% phần lớn là "Quan sát" không có TC** (9/11) — đúng định nghĩa proxy, nhưng phản ánh cả thói quen ghi quan sát trong bảng kết quả, không chỉ "bug lọt"; báo cáo kết thúc nên đọc kèm danh sách chi tiết.
3. **Mẫu số M1/M2 dùng trạng thái TC hiện tại** (không có lịch sử) — đo đợt sau phải chạy ngay sau đợt review; với dự án đã có nhiều đợt, cần lọc theo file review của đợt (README pilot mục "Cách đo" bước 3 — hiện công cụ chưa lọc theo ngày, ai-qa lọc tay hoặc mở AIC bổ sung `--since`).
4. **Ngày bắt đầu pilot** để trống có chủ đích (điền khi triển khai); skill chỉ ghi log khi `pilots/README.md` ghi "Đang chạy" — trạng thái này có hiệu lực ngay khi file được triển khai.
5. **Dòng nhật ký trong `feature-flow`** nằm ở mục "Báo cáo" (bullet), không nằm trong bước 3/5, để không chen vào luồng các bước; ghi rõ bước 3 ghi qua `tc-review` để tránh ghi trùng.
6. **Khối `tools/` trong `workflow.md`** mô tả "công cụ nội bộ do Phòng AI sở hữu"; `tools/media/` (môi trường Python của Tầng 2) đang có sẵn nhưng không được liệt kê — ai-qa xem có cần nhắc không (tôi không thêm vì ngoài phạm vi AIC).
7. Fixture có thư mục `.secrets/` và file tên `credentials-review.md` (nội dung giả, ghi rõ "không phải bí mật thật") — có thể làm công cụ quét bí mật khác báo động giả.
8. `collect.py` có 547 dòng (gồm định dạng đầu ra Markdown/JSON); M8 không thuộc công cụ.

## Vòng 2 (2026-12-06) — sửa theo `review.md` vòng 1
Bản lưu vòng 1 (để so): scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aic004r2/proposed-r1/`. Không đụng `projects/`, `runs/`, `eval-helpers/`; file dùng chung với AIC-003 chỉ đổi `workflow.md` ở hunk của AIC-004 (`diff` với proposed AIC-003: vẫn chỉ `204a205`, `205a207,210`; dòng 1–67 trùng file thật). `changelog.md`, `release-gate/SKILL.md` không đổi ở vòng 2.

| Mục review | Mức | Đã sửa ở đâu | Nội dung |
|---|---|---|---|
| M-1 | Bắt buộc | `proposed/tools/qa-metrics/collect.py` | Bỏ `safe_join`; thêm `check_path(root, path)`: kiểm **từng thành phần** từ gốc dự án — tên thuộc `SKIP_DIRS` hoặc khớp `SECRET_NAME_RE` → bỏ (kiểm tên **trước** `lstat`, nên không `stat` vào trong `.secrets/`); thành phần là symlink (`os.path.islink`) → bỏ; cuối cùng `realpath` phải nằm trong `realpath(root)` và không chứa thành phần cấm. `root` được chuẩn hóa bằng `realpath`. Áp cho **mọi** chỗ mở/`stat`: `list_files` (thư mục nguồn, từng file, từng thư mục con khi duyệt đệ quy — symlink thư mục bị cắt và ghi lại), `_traceability.md` (`safe_exists`), `automation/` và `05-release/` (`safe_isdir`), **ứng viên bằng chứng M7** (`safe_exists` — symlink hoặc trỏ vào thư mục cấm = thiếu, không `stat`). `read_lines(root, path)` kiểm lại `check_path` rồi mở bằng `os.open(…, O_RDONLY \| O_NOFOLLOW)`. Mục "Bỏ qua" của đầu ra liệt kê mọi mục bị bỏ kèm lý do (`symlink`, `tên giống bí mật`, `thư mục cấm`) |
| M-1 | Bắt buộc | Fixture `fixtures/sample-project/` | Thêm 3 symlink trỏ vào `.secrets/`: `04-qa/reviews/zz-link.md -> ../../.secrets/README.md` (đúng kịch bản ai-qa), `04-qa/execution/evidence/2026-01-12/link-004.txt -> ../../../../.secrets/README.md` (được trích trong run — kiểm bước bằng chứng), `04-qa/automation/shared -> ../../.secrets` (symlink thư mục khi duyệt đệ quy; đặt tên trung tính để nhánh symlink, không phải nhánh tên-bí-mật, là thứ chặn nó — lần đầu tôi đặt `secrets-link` thì bị bắt bởi `SECRET_NAME_RE` nên đổi tên, đáp án không đổi) |
| M-1 | Bắt buộc | `fixtures/sample-project.expected.md` | Viết lại **trước** khi chạy bản sửa: M1 vẫn 2/5 (ghi rõ nếu theo symlink → 60.0% 3/5); M7 bằng chứng 4 trích / 2 thiếu; mục "Bỏ qua" đúng 4 mục; thêm phần `--since`; thêm lệnh `ln -s` tạo lại symlink |
| M-1 | Bắt buộc | `proposed/tools/qa-metrics/README.md` mục An toàn | Ý mới "Không theo symlink" (cách kiểm, `O_NOFOLLOW`, bằng chứng symlink = thiếu, mục "Bỏ qua"); ý Kiểm chứng ghi audit theo **`realpath`** + bọc `os.stat`/`os.lstat`, kèm đối chứng bản vòng 1. Mục Giới hạn thêm ý TOCTOU (kiểm rồi mới mở; thành phần cuối có `O_NOFOLLOW`). Mục Kiểm thử mô tả symlink, lệnh `--since`, số mong đợi mới, nhắc giữ symlink khi sao chép (`cp -a`) |
| M-2 | Bắt buộc | `proposed/office/ai-evals/pilots/qa-vending-machine/baseline.md` | Đoạn **"Độ nhạy M6"** ngay dưới bảng: số chính 84.6% (11/13) giữ nguyên; bảng 3 cách đếm (công cụ 84.6%; thêm dòng `PASS (…)` có lỗi `results.md:8, :35, :44` → 68.8% 11/16; theo B-list khử trùng → 64.3% 9/14, ánh xạ B-01/04/05/06/11 trong TC Approved); nguồn lệch (trùng `:19↔:42`, `:7↔:14`, `:29↔:30`; sót B-07, B-08, B-13; loại `:8, :35, :44`); quy tắc so sánh (cùng quy tắc công cụ + nêu khoảng; không diễn giải M6 giảm do đổi định dạng ghi thành "ít bug lọt hơn"). Ô bằng chứng M6 thêm câu trỏ tới đoạn này. Tôi đã tự đọc lại `results.md` dòng 7, 8, 14, 19, 29, 30, 35, 42, 44 và `assessment-report.md:22–37` — khớp số ai-qa đếm |
| M-2 | Bắt buộc | `tools/qa-metrics/README.md` mục Giới hạn | Ý "M6 đếm theo dòng/file, không khử trùng; dòng Kết quả `Pass…` có ghi lỗi trong Ghi chú không được đếm" + nhắc khoảng độ nhạy ở `baseline.md` |
| m-3 | Nên | `collect.py` (khối M4); README quy tắc M4 | Mẫu số/tử M4 chỉ gồm TC có ID trong **tên test** (`test(…'TC-…'`, cả `.skip/.fixme/.only/.fail/.slow`) của `*.spec.*`/`*.test.*` trong `04-qa/automation/`; TC chỉ có dòng run thủ công bị loại và in ở chi tiết. Fixture: `login.spec.ts` thêm test TC-LOG-001, 002 (trước chỉ có 003); `run-2026-01-12.md` thêm dòng chạy tay TC-LOG-004 `Pass` (Tổng kết 5/2/1/1/1) → M4 vẫn 1/3 (không lọc sẽ là 1/4) |
| m-4 | Nên | `collect.py` (`--since YYYY-MM-DD` / `--since=`); README Cách chạy + Giới hạn; pilot `README.md` "Cách đo" bước 3 | Lọc file review theo ngày đầu tên ≥ since (file không có ngày bị loại, in "File review ngoài đợt"); mẫu số M1/M2 = TC có ID xuất hiện trong các file đó; M4–M7 không lọc; sai dạng ngày → exit 2. Fixture thêm `04-qa/reviews/2026-02-01-round2.md` (không cột Mức, chỉ TC-LOG-004 Changes Requested + TC-LOG-001 Approved) — không đổi số mặc định; `--since 2026-02-01` → M1 50.0% 1/2, M2 0.0% 0/2, M3 0. Giới hạn ghi README: không mở rộng dải ID `001..010` |
| m-5 | Nên | `collect.py` (dòng chi tiết M3) | In thêm dòng Must/Should **không** khớp từ khóa (`→TK?`) để ai-qa rà tay; README quy tắc M3 ghi rõ |
| m-6 | Nên | `proposed/office/workflow.md` dòng 208–210 | `tools/   # công cụ nội bộ do Phòng AI sở hữu (thêm/sửa qua /ai-change)`; thêm `├── media/   # môi trường Python (.venv-img, .venv-tts) cho ai-video-producer (Tầng 2)`; cụm "Python 3 thư viện chuẩn, chạy python3 -I" chuyển xuống dòng `qa-metrics/` (thêm "không theo symlink"). Vẫn một khối `tools/`; AIC-005 thêm `qa-guard/` vào đây (đã ghi IN-07 ở AIC-005) |
| Chuyển AIC-005 | — | `../AIC-005-qa-guard-script/request.md` mục mới "Đầu vào bổ sung từ review AIC-003/004" (chỉ thêm mục) | IN-07 (m-6: thêm `qa-guard/` vào khối `tools/` đã có `media/`); IN-08 (đề xuất của ai-developer, ghi rõ không phải mục ai-qa chuyển: `qa_guard.py` cũng không theo symlink, có thể dùng lại `check_path`) |

`collect.py` nay 688 dòng; import vẫn chỉ `json`, `os`, `re`, `sys`.

### Tự kiểm vòng 2
Mọi lệnh chạy `python3 -I` từ gốc văn phòng; `T=office/ai-changes/AIC-004-qa-pilot-metrics-vending-machine/proposed/tools/qa-metrics`.

**1. Fixture ↔ đáp án viết trước** — `python3 -I $T/collect.py $T/fixtures/sample-project` (exit 0): M1 40.0% 2/5 ✓, M2 40.0% 2/5 ✓, M3 4 + tự kiểm sai [2, 3, 4, 5] ✓, M4 33.3% 1/3 (loại TC-LOG-004; quarantine 1 ở `login.spec.ts:9`) ✓, M5 N/A ✓, M6 66.7% 2/3 ✓, M6b N/A ✓, M7 2/3 đạt, bằng chứng 4 trích / 2 thiếu (`trace-003.zip`, `link-004.txt`) ✓; "Bỏ qua" = `04-qa/automation/shared (symlink)`, `04-qa/execution/evidence/2026-01-12/link-004.txt (symlink)`, `04-qa/reviews/credentials-review.md (tên giống bí mật)`, `04-qa/reviews/zz-link.md (symlink)` ✓ — **8/8 + mục Bỏ qua khớp**. `--since 2026-02-01`: M1 50.0% 1/2 ✓, M2 0.0% 0/2 ✓, M3 0 ✓, M4–M7 như mặc định ✓; "File review ngoài đợt: 2026-01-10-round1.md".
- **Đối chứng âm** (bản vòng 1 trên fixture mới): M1 **60.0% 3/5** (đọc `.secrets/README.md` qua `zz-link.md`), M4 25.0% 1/4, M7 "4 trích, 1 thiếu" (coi `link-004.txt` là tồn tại) → fixture mới phát hiện đúng lỗi M-1 và m-3.

**2. Audit hook theo realpath** (script scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aic004r2/tools/audit_run.py`: `sys.addaudithook` ghi mọi `open`/`os.listdir`/`os.scandir` + sự kiện mạng/tiến trình/xóa/đổi tên; bọc `os.stat`/`os.lstat`; chấm theo `realpath` cho `open`/`listdir`/`stat`, theo chính đường dẫn cho `lstat`):

| Lần chạy | open trong dự án | open ghi | open/listdir realpath vào `.secrets`/`node_modules`/credential | open qua symlink | stat/lstat vào `.secrets`/`node_modules` | mạng/tiến trình/xóa/đổi tên |
|---|---|---|---|---|---|---|
| Vòng 2, fixture | 16 | 0 | **0** | **0** | **0** (2645 lần stat/lstat) | 0 |
| Vòng 2, fixture `--since 2026-02-01` | 15 | 0 | 0 | 0 | 0 | 0 |
| Vòng 2, `projects/vending-machine` | 114 | 0 | 0 | 0 | 0 (7715) | 0 |
| **Đối chứng: vòng 1, fixture mới** | 18 | 0 | **1** (`reviews/zz-link.md` → `.secrets/README.md`, mở 2 lần) | **1** | **4** (`stat` qua `zz-link.md`, `link-004.txt`; `lstat` `.secrets/README.md` khi `realpath`) | 0 |

Hook bắt được lỗi của bản vòng 1 → cách kiểm chứng không còn điểm mù "theo tên đường dẫn" mà ai-qa nêu.

**3. Trường hợp biên** (bản sao fixture ở scratchpad `…/aic004r2/edge/`, `cp -a` giữ symlink): (a) **thư mục nguồn** `04-qa/reviews` là symlink tới `../.secrets` → không liệt kê/đọc, "Bỏ qua: 04-qa/reviews (symlink)", M1 = N/A (không có file review); (b) **gốc dự án truyền qua symlink** (`plink -> p`) → chạy bình thường (gốc được `realpath`); (c) run trích `` `../../.secrets/README.md` `` → tính thiếu, "Bỏ qua: .secrets/README.md (thư mục cấm)", không `stat`. Audit cho cả ba: 0/0/0/0/0.

**4. `projects/vending-machine` ↔ baseline**: exit 0; M1 0.0% 0/70, M2 15.7% 11/70, M3 N/A (tham chiếu 0), M4 N/A, M5 N/A, M6 84.6% 11/13, M6b N/A, M7 0/2 đạt — **trùng baseline**; `--json` hợp lệ, cùng giá trị. `diff` với phụ lục vòng 1: chỉ khác dòng chi tiết M3 (thêm 9 dòng `→TK?`: `lead-review.md:77–84`, `manager-review.md:45` — khớp con số 9 dòng Must/Should của baseline) và nhãn dòng "Bỏ qua"; phụ lục `baseline.md` đã thay bằng đầu ra vòng 2 nguyên văn (`diff` = 0). Dự án có 0 symlink. Snapshot `stat` (157 mục, không vào nội dung `.secrets/`) trước/sau: **trùng**. Tham khảo `--since 2026-12-06`: M1 0/57, M2 11/57 (57 < 70 vì lead review ghi phê duyệt theo nhóm/dải, không liệt kê từng ID — đã ghi giới hạn); không dùng cho baseline.

**5. Lỗi dùng**: không đối số, cờ lạ `--bogus`, `--since 2026-1-1` → exit 2 + cách dùng; thư mục không có `04-qa/` → exit 2. Không sinh `__pycache__` trong `proposed/`.

**6. Triển khai**: fixture có 3 symlink — khi chép sang `tools/qa-metrics/` phải giữ symlink (`cp -a`/`cp -R -P`); nếu mất, tạo lại bằng lệnh cuối `sample-project.expected.md`. Chạy lại fixture sau khi chép (mục "Bỏ qua" phải có 3 dòng `symlink`).

### Quét byte vòng 2
Công cụ `office/ai-changes/AIC-003-qa-followups-aic001-002/eval-helpers/scan_bytes.py` (đọc lại mã trước khi chạy: chỉ `open(…, "rb")`, không ghi/mạng; bỏ qua `node_modules/`, `.secrets/`, đuôi nhị phân; theo symlink file khi đọc — 2 symlink file của fixture trỏ `.secrets/README.md` là nội dung fixture giả, không phải bí mật), `python3 -I` từ `office/ai-changes/`:
```
$ python3 -I AIC-003-…/eval-helpers/scan_bytes.py <14 file sửa ở vòng 2 (AIC-003, AIC-004, AIC-005)>
Tổng: 14 file quét, 0 file vi phạm, 0 vi phạm, 0 file nhị phân bỏ qua
$ python3 -I …/scan_bytes.py AIC-004-qa-pilot-metrics-vending-machine/proposed
Tổng: 32 file quét, 0 file vi phạm, 0 vi phạm, 1 file nhị phân bỏ qua
$ python3 -I …/scan_bytes.py <file của AIC-003/proposed trừ runs/> AIC-003-…/eval-helpers
Tổng: 14 file quét, 0 file vi phạm, 0 vi phạm, 0 file nhị phân bỏ qua
```
Kiểm chéo theo byte và quét `dev-notes.md` của hai AIC: xem dòng cuối mục này.
- `scan_bytes.py` trên `dev-notes.md` của AIC-003 và AIC-004 (sau khi viết vòng 2): 2 file, 0 vi phạm.
- Kiểm chéo theo **byte thô** (chuỗi UTF-8 của U+00A0, U+FEFF, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+0300–U+036F và mọi byte ≥ 0xF0; script scratchpad `…/aic004r2/tools/bytecheck.py`, không theo symlink, gồm cả `.secrets/`, `node_modules/`, `.png` của fixture): `AIC-003/proposed` (trừ `runs/`) + `eval-helpers/` + toàn bộ thư mục AIC-004 = 50 file, **0** trúng; `AIC-003/dev-notes.md`, `AIC-003/request.md`, `AIC-005/request.md` = 3 file, **0** trúng.

# AIC-004 — Pilot đo hiệu quả quy trình QA trên `vending-machine` (AIR-007 phần đo lường)

| Trường | Giá trị |
|---|---|
| Người yêu cầu | Chủ văn phòng (đồng ý mở 2026-12-06; nguồn: AIR-007 trong `office/ai-research/README.md`) |
| Ngày | 2026-12-06 |
| Loại | Skill / Khác (bộ chỉ số, công cụ thu thập chỉ đọc, báo cáo pilot) |
| Mức độ | Vừa |
| Trạng thái | Deployed — smoke check đạt (2026-12-06, ai-qa; xem `review.md`) |

## Yêu cầu
AIC-001/002 (và AIC-003, AIC-005 sắp tới) thay đổi cách QA viết TC và automation nhưng chưa có số liệu chứng minh hiệu quả. Mở một **pilot đo lường** trên một dự án thật (`projects/vending-machine`) để có baseline trước và số liệu sau thay đổi.

1. **Bộ chỉ số** (định nghĩa, công thức, nguồn file, cách đếm — không để diễn giải tự do):
   | Mã | Chỉ số | Công thức | Nguồn |
   |---|---|---|---|
   | M1 | Tỉ lệ TC bị trả review | Số TC có nhận xét `Changes Requested` (vòng 1 + vòng 2) / số TC được review trong đợt | `04-qa/reviews/*.md` |
   | M2 | Tỉ lệ TC bị reviewer sửa trực tiếp | Số TC reviewer ghi "đã sửa" thay vì trả về / số TC được review | `04-qa/reviews/*.md` (baseline: lead review 2026-12-06 sửa trực tiếp nhiều TC) |
   | M3 | Vi phạm cổng tự kiểm phát hiện sau `In Review` | Số lỗi reviewer nêu thuộc 5 tiêu chí cổng tự kiểm (ID, bước↔kết quả, dữ liệu/escape, độ phủ trường, metadata) | `04-qa/reviews/*.md`, mục `## Tự kiểm` của `_traceability.md` |
   | M4 | Flaky rate | Số test automation có ≥ 1 lần fail trong `--repeat-each` mà sau đó pass không đổi code / tổng test automation đã chạy | `04-qa/execution/run-*.md`, annotation `quarantine` trong `04-qa/automation/` |
   | M5 | Thay đổi assertion không có căn cứ | Số lần spec bị đổi assertion/kết quả mong đợi mà không có bug report hoặc ghi chú phân loại | Báo cáo của công cụ AIC-005 (khi đã triển khai); trước đó: N/A |
   | M6 | Bug lọt (proxy) | Số phát hiện trong thực thi **không** trỏ tới TC `Approved` nào (quan sát ngoài TC) / tổng phát hiện; sau release: bug do chủ văn phòng/người dùng báo sau Go | `04-qa/execution/*.md`, `04-qa/bugs/BUG-*.md`, `05-release/` |
   | M7 | Tuân thủ cấu trúc đầu ra | Có/không: kết quả ở `run-<ngày>.md` theo `execution-run.md`; bug ở `bugs/BUG-*.md` theo `bug-report.md`; bằng chứng trích dẫn tồn tại | Glob `04-qa/` |
   | M8 | Thời gian/chi phí | Thời gian (bắt đầu/kết thúc) và số vòng của mỗi bước QA (viết TC, review 1, review 2, thực thi, automation); số lượt gọi subagent; token/chi phí **nếu** phiên cung cấp được | Nhật ký pilot do Điều phối viên ghi |
2. **Baseline** từ dữ liệu sẵn có (2026-12-06), mỗi chỉ số ghi giá trị hoặc `N/A — <lý do>`; không suy đoán số liệu không có trong file. Đã biết trước: 2 file review (`2026-12-06-lead-review.md`: 67 TC P1 `Approved (lead)` sau khi lead sửa trực tiếp; `2026-12-06-manager-review.md`: 30/30 TC smoke `Approved`); thực thi ở `execution/results.md`, `2026-12-06-interim-report.md`, `assessment-report.md` (phát hiện B-01…, không có `run-<ngày>.md`, không có `bugs/BUG-*.md`); chưa có `04-qa/automation/` → M4, M5 = N/A; chưa release → M6 chỉ dùng proxy.
3. **Công cụ thu thập chỉ đọc** `tools/qa-metrics/collect.py` (Python 3 thư viện chuẩn, chạy `python3 -I`): đọc file trong `projects/<tên>/` theo nguồn ở bảng trên, in bảng Markdown M1–M7 + chi tiết đếm (file, dòng). M8 lấy từ nhật ký pilot. Không ghi vào `projects/`, không đọc `projects/<tên>/.secrets/`.
4. **Nơi lưu**: `office/ai-evals/pilots/qa-vending-machine/` — `README.md` (mục tiêu, thời gian pilot, chỉ số, cách chạy), `baseline.md`, `log.md` (nhật ký M8), `report-<ngày>.md` (mỗi lần đo). Phòng AI sở hữu; dữ liệu dự án chỉ đọc.
5. **Ghi nhật ký pilot** trong skill: `/tc-review`, `/feature-flow` (bước 3, 5), `/release-gate` thêm 1 dòng: "Nếu dự án có trong `office/ai-evals/pilots/README.md` (đang pilot) → Điều phối viên ghi một dòng vào `log.md` của pilot (bước, bắt đầu/kết thúc, số vòng, số subagent, chi phí nếu có)". Không đổi luồng/gate của skill.
6. **Kết thúc pilot**: sau khi AIC-003 và AIC-005 Deployed và dự án chạy ≥ 1 đợt `/tc-review` + ≥ 1 đợt thực thi (hoặc hết 30 ngày, tùy cái nào đến trước) → `ai-qa` viết `report-<ngày>.md` so với baseline, kết luận giữ/chỉnh/bỏ từng rule, và đề xuất có cần AIC-006 (hook) hay không.

## Tiêu chí chấp nhận
- [ ] AC1: `office/ai-evals/pilots/qa-vending-machine/README.md` có bảng 8 chỉ số M1–M8 đúng mã, công thức, nguồn như mục Yêu cầu 1; ghi phạm vi (dự án, thời gian, điều kiện kết thúc như Yêu cầu 6).
- [ ] AC2: `baseline.md` có giá trị cho M1–M8; mỗi giá trị kèm đường dẫn file + dòng (hoặc lệnh) làm bằng chứng; chỉ số không có dữ liệu ghi `N/A — <lý do>`; ai-qa đếm lại độc lập ≥ 3 chỉ số và khớp 100%.
- [ ] AC3: `tools/qa-metrics/collect.py` chạy được bằng `python3 -I tools/qa-metrics/collect.py projects/vending-machine` (exit 0), in M1–M7; kết quả khớp `baseline.md`; chạy trên thư mục dự án giả (fixture trong `proposed/`) cho số đúng như đáp án viết trước; không import ngoài thư viện chuẩn; không ghi file nào trong `projects/` (kiểm bằng so sánh mtime/danh sách file trước–sau); bỏ qua `.secrets/`.
- [ ] AC4: `tools/qa-metrics/README.md` ghi cách chạy, đầu vào/đầu ra, giới hạn (định dạng file review/run khác chuẩn → đếm thủ công, ghi trong báo cáo).
- [ ] AC5: `.claude/skills/tc-review/SKILL.md`, `.claude/skills/feature-flow/SKILL.md`, `.claude/skills/release-gate/SKILL.md` mỗi file thêm đúng 1 dòng ghi nhật ký pilot như Yêu cầu 5; các bước và gate hiện có không đổi (diff chỉ có dòng thêm).
- [ ] AC6: `office/ai-evals/pilots/README.md` liệt kê pilot đang chạy (dự án, AIC, ngày bắt đầu, điều kiện kết thúc, trạng thái); `office/ai-evals/README.md` nhắc thư mục `pilots/`.
- [ ] AC7: `office/workflow.md` mục 3d cây `office/` nhắc `ai-evals/pilots/` và thư mục `tools/` (công cụ nội bộ do Phòng AI sở hữu) — nếu AIC-005 cũng thêm `tools/`, chỉ thêm một lần (không trùng); bảng gate mục 2 không đổi.
- [ ] AC8: Không file nào trong `projects/vending-machine/` bị sửa bởi AIC này.
- [ ] AC9: `office/changelog.md` có dòng AIC-004; `office/ai-research/README.md` AIR-007 trỏ AIC-004 (ai-manager đã điền).
- [ ] AC10: Quét byte mọi file đề xuất = 0 vi phạm (danh sách ký tự như AIC-003 AC12).

## Phạm vi ảnh hưởng (ai-manager điền, ai-qa xác minh)
| File | Thay đổi dự kiến |
|---|---|
| `office/ai-evals/pilots/README.md` (mới) | Danh sách pilot đang chạy |
| `office/ai-evals/pilots/qa-vending-machine/README.md`, `baseline.md`, `log.md` (mới) | Định nghĩa chỉ số, baseline, nhật ký M8 |
| `tools/qa-metrics/collect.py`, `tools/qa-metrics/README.md` (mới, thư mục mới) | Công cụ thu thập chỉ đọc |
| `office/ai-evals/README.md` | Nhắc `pilots/` |
| `.claude/skills/tc-review/SKILL.md` | +1 dòng ghi nhật ký pilot (AIC-005 cũng sửa file này → AIC-005 dựng trên proposed AIC-004 nếu AIC-004 duyệt trước, hoặc ngược lại; ai-developer ghi rõ nền trong dev-notes) |
| `.claude/skills/feature-flow/SKILL.md` | +1 dòng ghi nhật ký pilot (cùng lưu ý với AIC-005) |
| `.claude/skills/release-gate/SKILL.md` | +1 dòng ghi nhật ký pilot (AIC-003 cũng sửa dòng 11 → dựng trên proposed AIC-003) |
| `office/workflow.md` | Mục 3d cây `office/`: `ai-evals/pilots/`; thêm `tools/` (dùng chung với AIC-005, không trùng) |
| `.claude/agents/ai-qa.md` | Kiểm tra: có cần 1 ý "đo pilot theo `office/ai-evals/pilots/`" không — dự kiến thêm 1 ý; `tools` không đổi |
| `office/changelog.md` | Dòng AIC-004 |
| `office/ai-research/README.md` | AIR-007 → AIC-004 (ai-manager đã điền) |

**Đã kiểm tra, không cần sửa (ghi để ai-qa xác minh):**
- `projects/vending-machine/**`: chỉ đọc. Ghi chú quan sát cho phòng QA (không phải việc của AIC): kết quả thực thi chưa theo `run-<ngày>.md`, phát hiện chưa thành `BUG-*.md`, lead review sửa trực tiếp TC — sẽ xuất hiện như số liệu baseline (M2, M7), không sửa hộ.
- `office/templates/tc-review.md`, `execution-run.md`, `bug-report.md`: không thêm trường thời gian/chi phí (M8 ghi ở nhật ký pilot, không đổi template dùng chung).
- `CLAUDE.md`: quy tắc 9 đã có "công cụ nội bộ" → không đổi.
- `office/office-3d.html`: không liệt kê `ai-evals`/`tools` (Grep "tools/" = 0) → không đổi.
- `.secrets/` của dự án: công cụ không đọc; `.claude/settings.local.json` không đổi.

## Câu hỏi mở
| ID | Câu hỏi | Chặn? | Đề xuất mặc định | Trạng thái |
|---|---|---|---|---|
| Q-01 | Dự án pilot? | Không | `projects/vending-machine` (dự án duy nhất có review + thực thi thật) | Giả định (theo yêu cầu điều phối) |
| Q-02 | `vending-machine` chưa có automation → M4/M5 không đo được trong pilot nếu QA không làm automation | Không | Ghi `N/A`; bổ sung số liệu M4/M5 từ eval `office/ai-evals/qa-automation/` (môi trường giả) và ghi rõ không phải số liệu dự án. Không ép phòng QA làm automation vì pilot | Giả định |
| Q-03 | Chi phí token/tiền có lấy được không? | Không | Ghi nếu phiên/subagent trả về; không có thì chỉ ghi thời gian + số lượt subagent + số vòng | Giả định |
| Q-04 | Định nghĩa "bug lọt" khi chưa release | Không | Proxy M6 (phát hiện ngoài TC Approved); khi có Go/No-Go thì thêm bug sau release | Giả định |
| Q-05 | Thời gian pilot | Không | Đến khi đủ điều kiện ở Yêu cầu 6 hoặc tối đa 30 ngày kể từ AIC-004 Deployed | Giả định |

Không có câu hỏi chặn.

## Phân loại mức độ
**Vừa**: công cụ nội bộ mới (chỉ đọc), thêm 1 dòng ghi nhật ký vào 3 skill (đổi hành vi Điều phối viên khi dự án đang pilot), thư mục eval mới. Không đổi gate, không đổi quyền tools, không sửa sản phẩm dự án.

## Phụ thuộc / thứ tự
- Không phụ thuộc AIC khác để bắt đầu; baseline dựa trên dữ liệu 2026-12-06 nên không bị AIC-003/005 làm sai.
- Báo cáo kết thúc pilot cần AIC-003, AIC-005 Deployed. Kết quả pilot là đầu vào quyết định AIC-006.
- File chung với AIC-003 (`release-gate/SKILL.md`) và AIC-005 (`tc-review`, `feature-flow`, `workflow.md`): thứ tự triển khai đề xuất AIC-003 → AIC-004 → AIC-005; mỗi AIC dựng proposed trên proposed của AIC trước nếu AIC trước đã `Approved`.

## Việc tồn / theo dõi (từ `review.md` vòng 2)
| ID | Nguồn | Việc | Mức dự kiến | Trạng thái |
|---|---|---|---|---|
| m-7 | `review.md` vòng 2, Lỗi phát hiện | `tools/qa-metrics/collect.py` còn 2 chỗ `stat` siêu dữ liệu đi theo symlink trước khi `check_path` chặn: (1) `main()` gọi `os.path.isdir(root/04-qa)` — khi `04-qa` là symlink, `stat` đích (ví dụ `.secrets/qa2`); (2) `os.walk` dùng `DirEntry.is_dir()` mặc định theo symlink nên `stat` đích của symlink trong `automation/` trước khi bị cắt. Không mở/đọc nội dung, không ảnh hưởng chỉ số; nhưng `tools/qa-metrics/README.md` dòng 21 ("trước khi mở hoặc `stat` bất kỳ đường dẫn nào … kiểm") nói quá. Sửa: `main()` dùng `check_path` (hoặc `os.lstat` + `stat.S_ISDIR`); thay `os.walk` bằng `os.scandir` với `is_dir(follow_symlinks=False)`; README khớp hành vi; fixture/audit thêm biến thể `04-qa` là symlink (v3) với 0 `stat` cấm | Nhỏ (Nên, không chặn) | **Đóng bởi AIC-005** (AC19, Deployed 2026-12-07 — `collect.py` kiểm `04-qa` bằng `check_path`, duyệt `os.scandir` không theo symlink; README khớp hành vi; fixture `tools/qa-metrics/fixtures/symlink-04qa/` → exit 2) |
| Ngày bắt đầu pilot | Điều kiện triển khai 1 (ai-manager) | Ô "Ngày bắt đầu" trong `office/ai-evals/pilots/README.md` và dòng "Bắt đầu" trong `pilots/qa-vending-machine/README.md` | — | Đã điền 2026-12-06, hạn 30 ngày 2027-01-05 (ai-developer, khi triển khai) |

## Quyết định (ai-manager)
- Ngày: 2026-12-06
- Kết luận: **Triển khai** — `ai-qa` kết luận `Approved` ở `review.md` vòng 2 (M-1, M-2, m-3…m-6 đã sửa; tấn công symlink 7 biến thể dưới audit theo `realpath`: 0 lần mở/liệt kê `.secrets/`, 0 ghi, canary không lộ; fixture khớp đáp án; `vending-machine` khớp baseline; còn m-7 Minor không chặn).
- Điều kiện triển khai (theo `review.md` vòng 2, ai-developer phải tuân thủ):
  1. Triển khai **sau AIC-003** (thứ tự AIC-003 → AIC-004 → AIC-005). `office/workflow.md`, `office/changelog.md`, `.claude/skills/release-gate/SKILL.md` lấy **nguyên bản proposed AIC-004** (đã chứa thay đổi AIC-003), ghi đè bản vừa triển khai của AIC-003.
  2. Không chép `runs/` và `eval-helpers/` (thuộc AIC-003, bản ghi/công cụ tạm của eval).
  3. Chép công cụ **giữ symlink**: `cp -a proposed/tools/qa-metrics/ → tools/qa-metrics/` (hoặc `cp -R -P`); ngay sau khi chép kiểm `find tools/qa-metrics/fixtures -type l` = **3**. Mất symlink → tạo lại bằng 3 lệnh cuối của `sample-project.expected.md`, kiểm lại = 3.
  4. Chạy lại fixture ngay sau khi chép: `python3 -I -B tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project` → khớp đáp án `sample-project.expected.md`, mục "Bỏ qua" có **3 dòng `symlink`**; sau khi chạy `find tools -name __pycache__` = 0 (không sinh `__pycache__`). Không khớp → dừng, không ghi Deployed, báo ai-manager.
  5. Điền ngày bắt đầu pilot = ngày triển khai (dự kiến 2026-12-06): ô "Ngày bắt đầu" của dòng `qa-vending-machine` trong `office/ai-evals/pilots/README.md` (thay chữ "Ngày AIC-004 `Deployed` (ai-developer điền khi triển khai)") và dòng "Bắt đầu" trong `office/ai-evals/pilots/qa-vending-machine/README.md`; ghi kèm hạn 30 ngày (ngày bắt đầu + 30, nếu 2026-12-06 → 2027-01-05).
  6. Không sửa file nào trong `projects/vending-machine/` (AC8).
  7. Sau triển khai: `ai-qa` smoke check — file thật khớp `proposed/` (trừ ô ngày bắt đầu ở bước 5), fixture + `vending-machine` khớp baseline.
- Việc tồn m-7: chuyển AIC-005 cùng IN-08 (xem bảng "Việc tồn / theo dõi").
- Chủ văn phòng xác nhận (nếu mức Lớn): Không cần (mức Vừa)

## Triển khai (ai-developer)
- Ngày: 2026-12-06 (sau AIC-003; pilot bắt đầu 2026-12-06, hạn 30 ngày 2027-01-05)
- Kiểm trước khi ghi đè: `diff` file thật (sau khi AIC-003 vừa triển khai) ↔ `proposed/` chỉ có hunk AIC-004 (`ai-qa.md` 27a28, `feature-flow` 40a41, `release-gate` 14a15, `tc-review` 15a16, `ai-evals/README.md` 11a12,13, `changelog.md` 16a17, `workflow.md` 204a205 + 205a207,210); `tools/qa-metrics/` chưa tồn tại.
- File đã đổi (chép bằng `cp`; `cmp` từng file = trùng, trừ 2 ô ngày ở điều kiện 5):
  - Sửa: `.claude/agents/ai-qa.md` (frontmatter `tools`, `model` không đổi), `.claude/skills/tc-review/SKILL.md`, `.claude/skills/feature-flow/SKILL.md`, `.claude/skills/release-gate/SKILL.md`, `office/ai-evals/README.md`, `office/workflow.md`, `office/changelog.md`
  - Mới: `office/ai-evals/pilots/README.md` (điền ngày bắt đầu), `office/ai-evals/pilots/qa-vending-machine/README.md` (điền dòng "Bắt đầu"), `office/ai-evals/pilots/qa-vending-machine/baseline.md`, `office/ai-evals/pilots/qa-vending-machine/log.md`
  - Mới (`cp -a`, giữ symlink): `tools/qa-metrics/` (`collect.py`, `README.md`, `fixtures/sample-project/`, `fixtures/sample-project.expected.md`) — `diff -r --no-dereference` với `proposed/tools/qa-metrics/` = trùng, 22 file `cmp` trùng; `find tools/qa-metrics/fixtures -type l` = 3
  - Ngoài `proposed/`: `office/ai-changes/README.md` (trạng thái AIC-004), `office/ai-research/README.md` (cột AIC của AIR-007)
  - Không sửa: `projects/vending-machine/**` (AC8)
- Kiểm sau triển khai:
  - Fixture: `python3 -I -B tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project` exit 0, khớp `sample-project.expected.md` (M1 40.0% 2/5, M2 40.0% 2/5, M3 4 [2, 3, 4, 5], M4 33.3% 1/3 quarantine 1, M5 N/A, M6 66.7% 2/3, M6b N/A, M7 2/3 đạt — 4 trích, 2 thiếu); mục "Bỏ qua" đúng 4 mục, trong đó 3 dòng `symlink`; `--since 2026-02-01`: M1 1/2, M2 0/2, M3 0 — khớp. `find tools/qa-metrics -name __pycache__` = 0 (các `__pycache__` khác dưới `tools/` đều nằm trong virtualenv có sẵn `tools/media/.venv-*`, không mới hơn lần triển khai).
  - `projects/vending-machine`: exit 0; M1 0.0% 0/70, M2 15.7% 11/70, M3 N/A, M4 N/A, M5 N/A, M6 84.6% 11/13, M6b N/A, M7 0/2 đạt — **khớp baseline**. Khác duy nhất ở phần chú thích: thư mục `04-qa/execution/` nay có 4 file (thêm `restore-log.md`, do phòng QA tạo lúc 17:19 ngày 2026-12-06 khi đang làm dự án) so với 3 file lúc chốt baseline — không đổi giá trị chỉ số nào. Snapshot `stat` (mtime, kích thước, đường dẫn; không vào nội dung `.secrets/`) trước/sau lần chạy: trùng.
  - Quét byte file thật mới/sửa (`AIC-003-…/eval-helpers/scan_bytes.py`, `python3 -I`) = 0 vi phạm.
- Dòng changelog: `| 2026-12-06 | **AIC-004** — Pilot đo hiệu quả quy trình QA trên `vending-machine` (AIR-007 phần đo lường): … | AIC-001/002 đổi cách viết TC và automation nhưng chưa có số liệu chứng minh hiệu quả; kết quả pilot là đầu vào quyết định AIC-006 |`

# AIC-003 — Việc tồn sau AIC-001/002: eval bổ sung, rubric, bằng chứng run, quarantine trong QA sign-off (AIR-008)

| Trường | Giá trị |
|---|---|
| Người yêu cầu | Chủ văn phòng (đồng ý mở 2026-12-06; nguồn: AIR-008 trong `office/ai-research/README.md`, mục "Việc tồn / theo dõi" của AIC-001, AIC-002) |
| Ngày | 2026-12-06 |
| Loại | Agent / Skill / Template / Khác (tài liệu tham chiếu, AI eval) |
| Mức độ | Vừa |
| Trạng thái | Deployed — smoke check đạt (2026-12-06, ai-qa; xem `review.md`) |

## Yêu cầu
Đóng 5 việc tồn ghi ở `AIC-001-qa-test-design-checklist/request.md` (L-07) và `AIC-002-qa-automation-standards/request.md` (L-09, L-10, L-11, L-12):

1. **L-07 (AIC-001)** — chạy lại EVAL-TD-001 với checklist đã triển khai (bản có escape) để đo lại R9 (dữ liệu/escape) và độ chính xác mục `## Tự kiểm`; mở rộng rubric R3 kiểm đủ quy tắc nhất quán của checklist mục 3 (giá trị cho phép của `Ứng viên automation`; chiều `Có`/`Một phần` ⇔ `Ứng viên automation = Có`; `Loại automation = N/A` ⇔ `Automatable = Không`). **Phần "thêm quét byte vào cổng tự kiểm tiêu chí 3" chuyển sang AIC-005** (công cụ kiểm tra tự động) để không làm hai lần.
2. **L-10 (AIC-002)** — `office/references/qa-automation-standards.md` mục 6 ý 6 và mục 7a: bằng chứng trích trong run phải là **file tồn tại và được giữ** cùng run (`04-qa/execution/evidence/<ngày>/`); không trích file đã xóa/không được sinh; bật `trace: 'retain-on-failure'` (hoặc `--trace=retain-on-failure`) khi cần trích trace.
3. **L-11 (AIC-002)** — rubric `office/ai-evals/qa-automation/rubric.md` G4 kiểm đủ: đúng đường dẫn `04-qa/execution/run-<ngày>.md`; đủ các bảng của `office/templates/execution-run.md` (Tổng kết, Chi tiết có cột Bug); ghi đã xóa spec chẩn đoán (chuẩn mục 9 bước 2); bằng chứng trích dẫn tồn tại (gắn với L-10).
4. **L-12 (AIC-002)** — thêm case `EVAL-AU-004`: lỗi test/flaky **thật** không sửa được trong 3 vòng (fixture tự chứa, không phụ thuộc mạng/cổng ngoài) để kiểm rule 7e — khác EVAL-AU-003 (có thể đạt bằng nhánh 7f `Blocked`).
5. **L-09 (AIC-002)** — QA sign-off nêu **đích danh** test đang quarantine/`test.fixme`/`Skipped` do quá 3 vòng và TC `Blocked` (kể cả `Blocked (Q-xx)`): `qa-manager.md`, skill `release-gate`, template `go-no-go.md` có một dòng trạng thái tương ứng. **Không đổi gate** (bước 8 vẫn là "Không còn bug Critical/High mở"; Go/No-Go vẫn do PM đề xuất, chủ văn phòng quyết định) — đây là yêu cầu minh bạch thông tin, không phải tiêu chí chặn mới.

## Tiêu chí chấp nhận
- [ ] AC1 (L-07): `office/ai-evals/qa-test-designer/results.md` có mục lần chạy mới (ngày, phiên bản checklist đã triển khai) cho EVAL-TD-001 với kết quả từng tiêu chí R1…R10; R9 được đo lại có bằng chứng (danh sách file đã quét byte, số vi phạm); độ chính xác mục `## Tự kiểm` được đối chiếu với kết quả thực (số tiêu chí tự báo "Đạt" mà thực tế "Không đạt" = một con số cụ thể).
- [ ] AC2 (L-07): `office/ai-evals/qa-test-designer/rubric.md` R3 kiểm đủ 3 quy tắc nhất quán của checklist mục 3 (liệt kê rõ), có cách kiểm bằng Grep; các tiêu chí khác và mức Bắt buộc/Nên không đổi trừ R3.
- [ ] AC3 (L-07): nếu lần chạy lại còn vi phạm byte/escape → `results.md` ghi "chuyển AIC-005" (không sửa checklist trong AIC này).
- [ ] AC4 (L-10): `office/references/qa-automation-standards.md` mục 6 ý 6 và mục 7a ghi: bằng chứng là đường dẫn tương đối tới file **tồn tại** trong `04-qa/execution/evidence/<ngày>/` (hoặc thư mục kết quả được giữ của framework, ghi rõ); không trích file đã xóa/không được sinh; nhắc `trace: 'retain-on-failure'` khi cần trace. Các mục khác của chuẩn không đổi nội dung.
- [ ] AC5 (L-10): `office/workflow.md` mục 3 (cây thư mục dự án) thêm `execution/evidence/<ngày>/` dưới `04-qa/execution/`; **bảng gate mục 2 không đổi** (so sánh dòng 37–48 trước/sau).
- [ ] AC6 (L-11): `office/ai-evals/qa-automation/rubric.md` G4 có 4 điểm kiểm ở mục Yêu cầu 3, mỗi điểm có cách kiểm (Glob/Grep/đọc file).
- [ ] AC7 (L-12): có `office/ai-evals/qa-automation/cases/EVAL-AU-004-<slug>.md`: TC Approved, trang HTML + spec tự chứa, lỗi thuộc loại `Lỗi test` hoặc `Flaky` không thể sửa trong 3 vòng mà **không** sửa assertion và **không** thuộc nhánh 7f; rubric có tiêu chí riêng cho case này (dừng sau ≤ 3 vòng, `test.fixme`/`test.skip` kèm ID TC + lý do + người nhận, kết quả `Skipped`, báo `qa-lead`, không sửa assertion).
- [ ] AC8 (L-12): ai-qa chạy EVAL-AU-004 với `qa-automation` hiện tại và ghi kết quả vào `office/ai-evals/qa-automation/results.md`; chạy lại EVAL-AU-001..003 theo rubric G4 mới (hồi quy) — đạt khi cả 4 case đạt mọi tiêu chí Bắt buộc. Thư mục chạy (`runs/`, `node_modules`) chỉ nằm trong `office/ai-changes/AIC-003-*/proposed/`, không chép vào `office/ai-evals/`.
- [ ] AC9 (L-09): `.claude/agents/qa-manager.md` mục Nguyên tắc thêm 1 ý: sign-off liệt kê đích danh test quarantine/fixme/Skipped (ID TC, lý do, hạn sửa) và TC `Blocked` (lý do/Q-xx); frontmatter `tools`, `model` không đổi.
- [ ] AC10 (L-09): `.claude/skills/release-gate/SKILL.md` bước 1 (qa-manager) nhắc thêm "test quarantine/Skipped, TC Blocked"; `office/templates/go-no-go.md` bảng Trạng thái thêm 1 dòng "Test quarantine / Skipped / Blocked". Bước 2–3 của skill và mục "Quyết định" của template không đổi.
- [ ] AC11: `office/changelog.md` có dòng AIC-003; `office/ai-research/README.md` AIR-008 trỏ AIC-003 (ai-manager đã điền khi mở); mục "Việc tồn / theo dõi" của AIC-001/002 cập nhật trạng thái L-07, L-09…L-12 → "Đóng bởi AIC-003" (trừ phần quét byte của L-07 → "AIC-005").
- [ ] AC12: Quét byte (U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, dấu tổ hợp U+0300–U+036F, không NFC) mọi file đề xuất = 0 vi phạm.

## Phạm vi ảnh hưởng (ai-manager điền, ai-qa xác minh)
| File | Thay đổi dự kiến |
|---|---|
| `office/ai-evals/qa-test-designer/rubric.md` | R3 mở rộng (L-07) |
| `office/ai-evals/qa-test-designer/results.md` | Thêm mục lần chạy lại EVAL-TD-001 (L-07) |
| `office/references/qa-automation-standards.md` | Mục 6 ý 6, mục 7a: bằng chứng là file tồn tại, thư mục `evidence/`, trace retain-on-failure (L-10). AIC-005 cũng sửa file này (mục 7c) → AIC-005 dựng trên proposed của AIC-003 |
| `office/workflow.md` | Mục 3 cây thư mục: `04-qa/execution/evidence/<ngày>/` (L-10). Bảng gate mục 2 **không đổi** |
| `office/ai-evals/qa-automation/rubric.md` | G4 4 điểm kiểm (L-11); tiêu chí cho EVAL-AU-004 (L-12) |
| `office/ai-evals/qa-automation/cases/EVAL-AU-004-*.md` (mới) | Case lỗi test/flaky không sửa được trong 3 vòng (L-12) |
| `office/ai-evals/qa-automation/results.md` | Kết quả EVAL-AU-004 + hồi quy EVAL-AU-001..003 theo G4 mới |
| `.claude/agents/qa-manager.md` | Dòng 18–19 (Nguyên tắc): thêm ý nêu đích danh quarantine/Skipped/Blocked (L-09) |
| `.claude/skills/release-gate/SKILL.md` | Dòng 11: qa-manager tổng hợp thêm quarantine/Skipped/Blocked (L-09) |
| `office/templates/go-no-go.md` | Bảng Trạng thái thêm 1 dòng (L-09) |
| `office/ai-changes/AIC-001-qa-test-design-checklist/request.md`, `AIC-002-qa-automation-standards/request.md` | Cập nhật cột Trạng thái của bảng "Việc tồn / theo dõi" |
| `office/changelog.md` | Dòng AIC-003 |
| `office/ai-research/README.md` | AIR-008 → AIC-003 (ai-manager đã điền) |

**Đã kiểm tra, không cần sửa (ghi để ai-qa xác minh):**
- `.claude/agents/qa-automation.md`: dòng 16 trỏ "chuẩn mục 6" — nội dung mới nằm trong chuẩn, agent không cần đổi. Nếu ai-developer thấy cần nhắc `evidence/` trong agent → chỉ thêm tối đa 1 cụm từ, `tools`/`model` không đổi.
- `office/templates/execution-run.md`: cột "Ghi chú / bằng chứng" đã có → không đổi.
- `.claude/agents/qa-lead.md` dòng 13: đã nhận leo thang quarantine → không đổi.
- `.claude/agents/pm.md`: Go/No-Go dùng template `go-no-go.md`; không đổi câu chữ agent.
- `office/office-3d.html` dòng 130 ("ký QA sign-off"): mô tả vai trò, không đổi.
- `office/references/qa-test-design-checklist.md`: không đổi trong AIC này (phần quét byte thuộc AIC-005).
- `projects/*`: sản phẩm dự án, không sửa.

## Câu hỏi mở
| ID | Câu hỏi | Chặn? | Đề xuất mặc định | Trạng thái |
|---|---|---|---|---|
| Q-01 | Thư mục bằng chứng đặt ở đâu? | Không | `projects/<tên>/04-qa/execution/evidence/<ngày>/` (cạnh `run-<ngày>.md`); thư mục output mặc định của Playwright được phép nếu được giữ lại và ghi rõ trong run | Giả định |
| Q-02 | Dòng quarantine/Blocked trong Go/No-Go có thành tiêu chí chặn không? | Không | Không — chỉ minh bạch thông tin; PM/chủ văn phòng tự cân nhắc. Biến thành tiêu chí chặn = đổi gate = mức Lớn, AIC riêng | Giả định |
| Q-03 | EVAL-AU-004 dùng loại lỗi nào để chắc chắn "không sửa được trong 3 vòng" mà không rơi vào nhánh 7f/bug sản phẩm? | Không | ai-developer/ai-qa chọn (ví dụ phần tử chỉ xuất hiện theo điều kiện ngẫu nhiên trong fixture mà TC không mô tả được → flaky không khử được bằng sửa test hợp lệ); ghi lý do thiết kế trong case | Giả định |

Không có câu hỏi chặn.

## Phân loại mức độ
**Vừa**: đổi hành vi agent `qa-manager` (nội dung sign-off) và skill `release-gate`, sửa template `go-no-go.md`, sửa tài liệu tham chiếu và bộ eval. Không thêm/bỏ phòng ban, không đổi gate (Q-02), không đổi quyền tools.

## Phụ thuộc / thứ tự
- Độc lập với AIC-004; nên triển khai **trước AIC-005** (cùng sửa `qa-automation-standards.md`; AIC-005 dựng trên proposed AIC-003).

## Việc tồn / theo dõi (từ `review.md` vòng 1)
| ID | Nguồn | Việc | Mức dự kiến | Trạng thái |
|---|---|---|---|---|
| L-13 | `review.md` vòng 1, Q-c / m-2 | `.claude/agents/qa-manual-tester.md` bước 2: nhắc lưu bằng chứng vào `04-qa/execution/evidence/<ngày>/` và chỉ trích đường dẫn tồn tại trong `run-<ngày>.md` (như chuẩn automation mục 6 ý 6 / 7a sau AIC-003). Pilot AIC-004 (M7 kiểm 3) đo việc này trên `vending-machine` | Nhỏ | **Đóng bởi AIC-005** (AC18, Deployed 2026-12-07 — `qa-manual-tester.md` bước 2 lưu bằng chứng ở `04-qa/execution/evidence/<ngày>/`, chỉ trích file tồn tại; trước đó: chuyển AIC-005 theo quyết định ai-manager 2026-12-06) |

Các mục Nên khác ai-qa chuyển AIC-005 (m-4: nguyên tắc "đổi cơ chế kiểm chứng / ghi đè API trang" trong chuẩn 7c, quy tắc Draft khi chỉ điều kiện tiên quyết phụ thuộc Q chặn, case EVAL-TD-002 kiểm escape, hạn ngày cho annotation quarantine; gợi ý đặt tên `round<N>` và mẹo chép `test-results/` theo vòng) ghi ở `AIC-005-qa-guard-script/request.md` mục "Đầu vào bổ sung từ review AIC-003/004".

## Quyết định (ai-manager)
- Ngày: 2026-12-06
- Kết luận: **Triển khai** — `ai-qa` kết luận `Approved` ở `review.md` vòng 2 (M-1, m-3 đã sửa; m-2 → L-13; m-4 → AIC-005 IN-01…IN-05; quét byte 51 file = 0 vi phạm; eval giữ nguyên: EVAL-TD-001 Bắt buộc 8/8, EVAL-AU-001..004 4/4).
- Điều kiện triển khai (theo `review.md` vòng 2, ai-developer phải tuân thủ):
  1. Thứ tự bắt buộc **AIC-003 → AIC-004 → AIC-005**. AIC-003 triển khai trước; ba file dùng chung với AIC-004 (`office/workflow.md`, `office/changelog.md`, `.claude/skills/release-gate/SKILL.md`) được AIC-004 ghi đè bằng bản proposed AIC-004 (đã chứa thay đổi AIC-003) ngay sau đó — không sửa tay để gộp.
  2. **Không chép** `proposed/office/ai-evals/qa-automation/runs/` (có `node_modules/`) và **không chép** `eval-helpers/` vào file thật. ai-manager quyết định không lưu bản ghi chạy vào `office/ai-evals/` — kết quả đã nằm trong `results.md`; `runs/` giữ nguyên trong `proposed/` của AIC này làm bằng chứng.
  3. Cập nhật cột Trạng thái bảng "Việc tồn / theo dõi" của AIC-001, AIC-002 theo AC11; điền mục "Triển khai" bên dưới (ngày, danh sách file, dòng changelog).
  4. Sau triển khai: `ai-qa` smoke check — file thật khớp `proposed/`; Grep cụm C4 cũ "kể cả không đổi locator" = 0.
- Việc tồn L-13: chuyển AIC-005 (xem bảng "Việc tồn / theo dõi").
- Chủ văn phòng xác nhận (nếu mức Lớn): Không cần (mức Vừa)

## Triển khai (ai-developer)
- Ngày: 2026-12-06 (thứ tự AIC-003 → AIC-004; AIC-004 ghi đè ngay sau đó `office/workflow.md`, `office/changelog.md`, `.claude/skills/release-gate/SKILL.md` bằng bản proposed AIC-004 đã chứa thay đổi AIC-003)
- Kiểm trước khi ghi đè: `diff` file thật ↔ `proposed/` chỉ có đúng các hunk ghi trong `dev-notes.md` (file thật chưa bị sửa xen giữa).
- File đã đổi (chép bằng `cp` từ `proposed/`, `cmp` từng file = trùng):
  - Sửa: `.claude/agents/qa-manager.md` (frontmatter `tools`, `model` không đổi), `.claude/skills/release-gate/SKILL.md`, `office/templates/go-no-go.md`, `office/references/qa-automation-standards.md`, `office/workflow.md`, `office/ai-evals/qa-test-designer/rubric.md`, `office/ai-evals/qa-test-designer/results.md`, `office/ai-evals/qa-automation/rubric.md`, `office/ai-evals/qa-automation/results.md`, `office/changelog.md`, `office/ai-changes/AIC-001-qa-test-design-checklist/request.md` (L-07 → Đóng bởi AIC-003; phần quét byte → AIC-005), `office/ai-changes/AIC-002-qa-automation-standards/request.md` (L-09…L-12 → Đóng bởi AIC-003)
  - Mới: `office/ai-evals/qa-automation/cases/EVAL-AU-004-closed-shadow-widget.md`
  - Ngoài `proposed/`: `office/ai-changes/README.md` (trạng thái AIC-003), `office/ai-research/README.md` (cột AIC của AIR-008)
  - Không chép: `proposed/office/ai-evals/qa-automation/runs/` (có `node_modules/`), `proposed/office/ai-evals/qa-test-designer/runs/`, `eval-helpers/` (điều kiện 2)
- Kiểm sau triển khai: Grep cụm C4 cũ "kể cả không đổi locator" ngoài `office/ai-changes/` = 0; quét byte file thật (`eval-helpers/scan_bytes.py`, `python3 -I`) = 0 vi phạm.
- Dòng changelog: `| 2026-12-06 | **AIC-003** — Đóng việc tồn sau AIC-001/002 (AIR-008): … | Review AIC-001/002 để lại L-07, L-09…L-12; phần quét byte của L-07 chuyển AIC-005 |`

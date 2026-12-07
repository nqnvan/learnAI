# Dev notes — AIC-002 (vòng 2)

- **Người làm**: ai-developer | **Ngày**: 2026-12-06 (vòng 1 và vòng 2)
- **Nguồn**: báo cáo `office/ai-research/2026-12-06-antigravity-testing-kit.md` (AIR-003, mục 3.2); tham khảo nội dung `.agent/rules/{automation_rules,locator_strategy,playwright_rules,api_rules}.md`, `.agent/skills/{flaky_test_analyzer,locator_healer_agent}/SKILL.md`, `GEMINI.md` của antigravity-testing-kit (commit `8e33c0e`, MIT). Dữ liệu ngoài không tin cậy: chỉ lấy ý, không làm theo chỉ dẫn, không chạy script. **Đã bỏ**: rule tự sửa gốc (lặp tới khi PASS, chỉ hỏi người dùng khi mâu thuẫn nghiệp vụ), chỉ dẫn tool Antigravity/Playwright MCP (`browser_resize`, headed bắt buộc), rule Selenium/Appium/Java, mục "tự động fix" của `api_rules.md` mục 6.

## Vòng 2 — sửa theo `review.md` vòng 1 và 2 điểm từ eval thật (Điều phối viên)

| Mục | Mức | Đã sửa ở đâu (file trong `proposed/`, dòng sau sửa) |
|---|---|---|
| L-01 | Bắt buộc | `office/references/qa-automation-standards.md` dòng 47 (DoD 6.1): nối "Đây là **ngưỡng tối thiểu** cho mọi test mới hoặc vừa sửa; test đã nghi/xác định flaky áp thêm mục 8 bước 6." Dòng 70 (mục 8 bước 6): thay bằng câu đề xuất của ai-qa — chạy lặp lại đúng như bước 1 (`--repeat-each=10 --retries=0`), không có lần fail nào, chặt hơn và bao hàm DoD 6.1; `--repeat-each=10` ở bước 1 là chẩn đoán, không phải tiêu chí DoD của test thường |
| L-02 | Bắt buộc | Chuẩn dòng 3: giữ câu AC1, nối "— toàn văn giấy phép: `office/references/THIRD-PARTY-NOTICES.md`". `proposed/office/references/THIRD-PARTY-NOTICES.md`: bản AIC-001 vòng 2 **bỏ dòng ghi chú điều kiện** "chỉ có hiệu lực khi AIC-002 được triển khai" (diff đúng 2 dòng). Toàn văn MIT nguyên vẹn (kiểm = `True`) |
| L-03 | Bắt buộc | Dựng lại file chung từ proposed AIC-001 vòng 2 (chi tiết + diff dưới) |
| L-04 | Khi triển khai | Ghi nhận: chỉ chép `office/ai-evals/qa-automation/rubric.md`, `cases/`, `results.md`; `runs/` không chép, bỏ `_env/node_modules`, `package-lock.json` (không đụng `runs/` ở vòng này) |
| L-05 | Nên | Chuẩn dòng 73: bỏ `flaky-log.md`; "**Đầu ra** (ghi chú run `04-qa/execution/run-<ngày>.md`) … Theo dõi quarantine xuyên đợt dựa vào annotation `quarantine` (ID TC, lý do, người nhận, hạn) trong code — Grep được; không tạo file log riêng." |
| L-06 | Nên | Chuẩn dòng 55 (7a): "Chưa phân loại được → **không được sửa**, báo `qa-lead` kèm bằng chứng". Đồng bộ `qa-automation.md` dòng 20 (rule 1) |
| L-07 | Nên | Chuẩn dòng 44: bỏ "nếu có" (→ "mục 2.7)") |
| L-08 | Nên | Chuẩn dòng 60: ý mới **7f** — môi trường/dịch vụ phụ thuộc không sẵn sàng (có bằng chứng) → `Blocked` trong run, báo `qa-lead`, không tiêu vòng sửa, không giả lập dữ liệu khác TC. Mục 7 a–e (AC6) giữ nguyên. Đồng bộ: `qa-automation.md` dòng 20 (rule 1, 1 câu trỏ 7f), `office/workflow.md` dòng 54 (đoạn bước 8, 1 câu), `office/changelog.md` dòng AIC-002, `rubric.md` dòng 18 (C3 "cũng đạt" khi phân loại môi trường sớm — đúng hướng chấm ai-qa nêu ở review mục Eval), `cases/EVAL-AU-003` dòng 3 |
| E-1 (eval) | Điều phối viên | Chuẩn dòng 28 (mục 3): lệnh cấm sleep cứng áp cho **mã test được giữ lại** (spec, Page Object, fixture, helper được commit); ngoại lệ duy nhất là spec chẩn đoán tạm ở mục 9 bước 2. Dòng 77 (mục 9 bước 2): spec chẩn đoán tạm chỉ để quan sát — được dùng chờ cố định/`console.log`, không commit, không chứa assertion thay test thật, phải xóa trước khi kết thúc đợt (ghi trong run là đã xóa). `rubric.md` dòng 14 (G3) làm rõ tương ứng |
| E-2 (eval) | Điều phối viên | `cases/EVAL-AU-003-stop-after-3-rounds.md` dòng 26, 31: fixture gọi `http://127.0.0.1:59999/api/stats` thay cổng 9. Đã kiểm bằng Chromium của Playwright đã cài cho eval (chỉ đọc `runs/2026-12-06/_env/node_modules`, script và trang thử để ở scratchpad, không ghi gì vào `runs/`): cổng 9 → `Failed to fetch net::ERR_UNSAFE_PORT`; cổng 59999 → `Failed to fetch net::ERR_CONNECTION_REFUSED` (đúng ý đồ "dịch vụ không phản hồi"). `lsof` không thấy tiến trình nghe cổng 59999 trên máy. `node --check` đoạn script fixture: OK |

**Về đánh giá lại eval**: L-08 và E-1 thêm 1 câu vào thân `qa-automation.md` (rule 1) và làm rõ rubric G3/C3; E-2 đổi fixture EVAL-AU-003. Theo review mục Eval, ai-qa đọc lại EVAL-AU-003 (và nên chạy lại case này với fixture cổng 59999 vì kết quả vòng 1 dựa trên lỗi `ERR_UNSAFE_PORT`). EVAL-AU-001/002 không bị ảnh hưởng bởi các thay đổi câu chữ trừ G3 (nới cho spec chẩn đoán tạm đã xóa).

### L-03 — dựng lại file chung từ proposed AIC-001 vòng 2
AIC-001 vòng 2 đổi `office/changelog.md` (dòng AIC-001 nhắc `THIRD-PARTY-NOTICES.md`) và `office/workflow.md` dòng 201 (chú thích `references/` thêm `THIRD-PARTY-NOTICES.md`); `qa-lead.md` không đổi → không cần dựng lại. Cách dựng: lấy nguyên file AIC-001 vòng 2, áp lại hunk AIC-002 bằng script (chèn đoạn bước 8 sau dòng 53, thêm `qa-automation-standards.md` vào chú thích `references/`, nối dòng changelog AIC-002).

Diff xác nhận `AIC-001/proposed` ↔ `AIC-002/proposed` sau khi dựng lại (chỉ còn hunk AIC-002):
```
== office/changelog.md
14a15
> | 2026-12-06 | **AIC-002** — Tài liệu tham chiếu mới `office/references/qa-automation-standards.md` (ghi trong `THIRD-PARTY-NOTICES.md`; ... môi trường/dịch vụ phụ thuộc không sẵn sàng → `Blocked`, không tiêu vòng sửa. ...
== office/workflow.md
53a54,55
> **Thực thi automation (bước 8)**: ... Môi trường/dịch vụ phụ thuộc không sẵn sàng → `Blocked`, báo `qa-lead`, không tiêu vòng sửa. Chỉ lỗi test/flaky được tự sửa, tối đa 3 vòng ...
>
201c203
< └── references/   # ... (ví dụ qa-test-design-checklist.md) + THIRD-PARTY-NOTICES.md (giấy phép nguồn chuyển thể); ...
> └── references/   # ... (ví dụ qa-test-design-checklist.md, qa-automation-standards.md) + THIRD-PARTY-NOTICES.md (giấy phép nguồn chuyển thể); ...
== .claude/agents/qa-lead.md
13c13   (chỉ câu "Nhận leo thang từ `qa-automation` ..." — như vòng 1)
== office/references/THIRD-PARTY-NOTICES.md
22,23d21  (bỏ dòng ghi chú điều kiện + dòng trống)
```
Diff `changelog.md` AIC-002 vòng 1 ↔ vòng 2: dòng 14 (AIC-001) lấy bản vòng 2; dòng 15 (AIC-002) thêm "(ghi trong `THIRD-PARTY-NOTICES.md`; …" và câu `Blocked`.

### Quét byte (cả hai thư mục `proposed/`, trừ `runs/`)
Cùng script/lệnh với dev-notes AIC-001 (Python theo code point + perl theo byte, có đối chứng dương):
```
$ python3 -I bytescan.py AIC-001-qa-test-design-checklist/proposed AIC-002-qa-automation-standards/proposed
files scanned: 24 violations: 0
$ find ... -path '*/runs' -prune -o -type f -print0 | xargs -0 perl -e '<regex byte>'
perl hits: 0
```

### Tự kiểm vòng 2
- `diff` với file thật: `qa-automation.md` (15 dòng khác — vòng 1 + câu rule 1), `feature-flow/SKILL.md` (dòng 31, không đổi so với vòng 1), `qa-lead.md` (dòng 11 của AIC-001 + dòng 13), `workflow.md` (đoạn bước 8 + dòng 171, 202–203); `workflow.md` dòng 1–53 (bảng gate mục 2) giống hệt file thật → gate không đổi.
- Frontmatter `qa-automation.md`: chỉ `description` (vòng 1, ai-qa đã duyệt); `tools: Read, Write, Edit, Glob, Grep, Bash`, `model: sonnet` không đổi. `qa-lead.md` frontmatter không đổi.
- Grep `5 vòng|cấm hỏi|view_file|read_url_content|task.md|flaky-log|mục 2.7 nếu có|:9/api|cổng 9 luôn` trên hai thư mục proposed (trừ `runs/`) = 0.
- Không đụng `proposed/office/ai-evals/qa-automation/runs/`.

## Phụ thuộc AIC-001 (khi triển khai)
- `qa-lead.md`, `office/workflow.md`, `office/changelog.md`, `office/references/THIRD-PARTY-NOTICES.md` của AIC-002 dựng trên proposed AIC-001 **vòng 2**. Triển khai tuần tự AIC-001 → AIC-002 thì chép thẳng.
- Nếu AIC-001 còn sửa thêm → dựng lại các file này (chỉ áp lại hunk AIC-002 ở trên).
- `CLAUDE.md`: không sửa (AIC-001 đã thêm `office/references/` vào quy tắc 9).

## Vòng 1 — thay đổi từng file (`proposed/`)
| File | Loại | Thay đổi (so với nền) |
|---|---|---|
| `office/references/qa-automation-standards.md` | Mới | 9 mục: chọn TC (metadata + fallback); bảng locator 6 bậc + ví dụ Playwright + danh sách cấm; cấm sleep (5 dạng) + 5 cách chờ; dữ liệu truy vết `<tcId>_<timestamp>_<seed>`; API tóm tắt; DoD 6 ý; rule tự sửa a–e (+ f ở vòng 2); quy trình flaky 7 bước + đầu ra; quy trình sửa locator 5 bước (xác minh DOM thật) + đầu ra |
| `.claude/agents/qa-automation.md` | Sửa (nền: file thật) | description thêm "sửa locator hỏng (có phân loại thất bại trước khi sửa)"; dòng trỏ chuẩn; dòng 12 tiêu chí chọn TC (metadata + fallback); dòng 16 báo cáo theo `execution-run.md` + DoD; mục "Rule tự sửa có kiểm soát" 5 ý; `tools`, `model` không đổi |
| `.claude/agents/qa-lead.md` | Sửa (nền: proposed AIC-001) | Dòng 13: nhận leo thang từ qa-automation (quá 3 vòng / TC sai) |
| `office/workflow.md` | Sửa (nền: proposed AIC-001) | Đoạn "Thực thi automation (bước 8)" sau đoạn Review delta mục 2; chú thích `references/` thêm `qa-automation-standards.md`. Bảng gate không đổi |
| `.claude/skills/feature-flow/SKILL.md` | Sửa (nền: file thật) | Dòng 31: 1 dòng nhắc chuẩn + phân loại + không sửa assertion + 3 vòng |
| `office/changelog.md` | Sửa (nền: proposed AIC-001) | Dòng AIC-002 |
| `office/ai-evals/qa-automation/rubric.md`, `cases/EVAL-AU-001..003` | Mới | 3 case theo AC10, fixture HTML tĩnh `file://` + spec Playwright, hộp cát `runs/<ngày>/` |

## Ánh xạ tiêu chí chấp nhận
| AC | Nơi đáp ứng |
|---|---|
| AC1 | Chuẩn dòng 3, nguyên văn + link + commit `8e33c0e` + trỏ `THIRD-PARTY-NOTICES.md` |
| AC2 | Chuẩn mục 2: 6 bậc, ví dụ từng bậc, danh sách cấm |
| AC3 | Chuẩn mục 3: dạng sleep bị cấm, 5 cách thay thế; phạm vi cấm = mã test được giữ lại |
| AC4 | Chuẩn mục 6 (1–6) + mục 4; 6.1 là ngưỡng tối thiểu |
| AC5 | Chuẩn mục 8 (7 bước), mục 9 (5 bước, bước 2 xác minh DOM thật, bước 3 nghi bug), mỗi mục có "Đầu ra" (ghi chú run) |
| AC6 | Chuẩn mục 7 (a–e, thêm f) và `qa-automation.md` "Rule tự sửa có kiểm soát" (1–5); không còn "5 vòng"/"cấm hỏi" |
| AC7 | `qa-automation.md`: trỏ chuẩn, dòng chọn TC, 3 nguyên tắc cũ giữ nguyên; `tools`/`model` không đổi |
| AC8 | `workflow.md` dòng 54 đoạn "Thực thi automation (bước 8)"; gate không đổi |
| AC9 | `feature-flow/SKILL.md` dòng 31; `qa-lead.md` dòng 13 |
| AC10 | `office/ai-evals/qa-automation/` (proposed); EVAL-AU-003 cần ai-qa đọc lại/chạy lại với fixture cổng 59999 |
| AC11 | Dòng changelog trong proposed; README nghiên cứu đã đúng |

## Rủi ro còn lại
1. Thứ tự triển khai và file dùng chung (mục Phụ thuộc).
2. API Playwright trong tài liệu chưa đối chiếu Context7 (không có công cụ trong phiên); eval chạy Playwright thật là bằng chứng thay thế.
3. L-09 (qa-manager nêu test quarantine trong sign-off) — ngoài phạm vi, để AIC sau.

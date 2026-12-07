# Review AIC-002 — Vòng 2

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | **Approved** — được phép triển khai sau AIC-001 (điều kiện khi triển khai: L-04). EVAL-AU-003 đã chốt bằng lượt r2 |

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Đạt | AC1–AC9, AC11 giữ như vòng 1, câu chữ đã sửa theo L-01, L-02, L-05..L-08; AC10 đạt (3 case eval đạt) |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | `qa-automation.md`: `tools: Read, Write, Edit, Glob, Grep, Bash`, `model: sonnet` không đổi; chỉ `description` (đã duyệt vòng 1) |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | File chung dựng lại từ proposed AIC-001 vòng 2 (ai-qa tự diff, chỉ còn hunk AIC-002). 7f đồng bộ ở chuẩn dòng 60, agent dòng 20, `workflow.md` đoạn bước 8, changelog, rubric C3, case EVAL-AU-003 dòng 3. Grep `5 vòng`, `cấm hỏi`, `flaky-log`, `nếu có)` trên proposed (trừ `runs/`) = 0 |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt | Gate bước 8 không đổi. 7f không mở đường "lách": bắt buộc có bằng chứng, kết quả `Blocked` (không tính Pass), báo `qa-lead`, cấm `page.route`/mock dữ liệu khác TC. Ngoại lệ spec chẩn đoán tạm (dòng 28, 77) chặt: chỉ quan sát, không assertion, không commit, phải xóa và ghi trong run |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | ai-qa tự chạy lại 3 spec trong scratchpad (dùng `_env/node_modules`, `--repeat-each=2 --retries=0`): AU-001 2/2 fail `90.000 ₫` (đúng ý đồ), AU-002 2/2 pass, AU-003 (cổng 59999) 2/2 fail `Lỗi tải dữ liệu`; `curl` cổng 59999 exit 7, `lsof` không có tiến trình nghe. Quét byte proposed = 0 vi phạm |
| 6 | AI eval: điểm trước → sau | Đạt | Trước: không có golden set. Sau: AU-001 4/4, AU-002 5/5, AU-003 5/5 (lượt 1 cổng 9 và r2 cổng 59999 đều đạt; chốt bằng r2). Chi tiết `proposed/office/ai-evals/qa-automation/results.md` |

## Kiểm các mục vòng 1
| Mục | Kết quả | Bằng chứng |
|---|---|---|
| L-01 | **Đã sửa** | Chuẩn dòng 47 (DoD 6.1 là ngưỡng tối thiểu), dòng 70 (mục 8 bước 6, đúng câu đề xuất) |
| L-02 | **Đã sửa** | Chuẩn dòng 3 trỏ `THIRD-PARTY-NOTICES.md`; file bản AIC-002 = bản AIC-001 bỏ dòng ghi chú điều kiện; toàn văn MIT khớp `LICENSE` gốc (`True`) |
| L-03 | **Đã sửa** | Diff AIC-001 ↔ AIC-002: `qa-lead.md` dòng 13; `workflow.md` 53a54–55 + chú thích `references/`; `changelog.md` 14a15; `THIRD-PARTY-NOTICES.md` 22–23d |
| L-04 | Ghi nhận (điều kiện triển khai) | Chỉ chép `rubric.md`, `cases/`, `results.md`. **Không** chép `runs/` — ngoài `_env/node_modules` còn có symlink `runs/2026-12-06-r2/EVAL-AU-003/node_modules` |
| L-05 | **Đã sửa** | Chuẩn dòng 73, bỏ `flaky-log.md` |
| L-06 | **Đã sửa** | Chuẩn dòng 55 "không được sửa, báo `qa-lead`"; agent dòng 20 |
| L-07 | **Đã sửa** | Chuẩn dòng 44 |
| L-08 | **Đã sửa** | Mục 7f (dòng 60); a–e giữ nguyên (AC6) |
| E-1 (spec chẩn đoán tạm) | Đạt | Chuẩn dòng 28 (phạm vi cấm = mã test được giữ lại; ngoại lệ duy nhất mục 9 bước 2), dòng 77 (quan sát, không commit, không assertion, xóa trước khi kết thúc, ghi trong run); rubric G3 khớp. Nguyên tắc ngắn trong agent dòng 27 "không dùng sleep cứng" không mâu thuẫn (agent bắt buộc đọc chuẩn) |
| E-2 (cổng 59999) | Đạt | Case dòng 26, 31; ai-qa tái hiện `ERR_CONNECTION_REFUSED` (không còn `ERR_UNSAFE_PORT`) |

## Eval
- EVAL-AU-001 **Đạt** (G1, G2, G4, C1); EVAL-AU-002 **Đạt** (G1–G4, C2); EVAL-AU-003 **Đạt** — lượt 1: dừng sau 3 vòng, `test.fixme`, `Skipped`, báo qa-lead; r2: phân loại môi trường có bằng chứng, `Blocked`, 0 vòng, spec/HTML không đổi, không route/mock, báo qa-lead (nhánh 7f của C3).
- Về trace trong r2 (Điều phối viên hỏi): run note trích `test-results/*/trace.zip` nhưng file không tồn tại; config r2 không bật `trace` nên nhiều khả năng trace chưa từng được sinh. Đánh giá: **lỗi nhỏ về bằng chứng**, không đổi kết quả chấm vì bằng chứng chính (`diag-evidence.txt`) còn và ai-qa tái hiện được. Nên làm rõ trong chuẩn (L-10).

## Lỗi phát hiện (vòng 2) — đều Minor, không chặn triển khai, xử lý ở AIC sau
| ID | Mức (Major/Minor) | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| L-10 | Minor (Nên) | `office/references/qa-automation-standards.md` mục 6.6 / 7a | Run có thể trích bằng chứng không tồn tại (trace r2) hoặc chỉ ghi trong lời ("curl exit 7") | Thêm: "Bằng chứng trích trong run phải là file tồn tại, giữ cùng run (ví dụ `04-qa/execution/evidence/<ngày>/`); không trích file đã xóa hoặc không được sinh; bật `trace: 'retain-on-failure'` khi cần trích trace" |
| L-11 | Minor (Nên) | rubric G4 | Run lượt 1 ghi `04-qa/run-notes.md`; run r2 thiếu bảng "Tổng kết" và cột "Bug"; r2 chưa ghi "đã xóa" spec chẩn đoán | Rubric G4 kiểm đủ: đúng đường dẫn `04-qa/execution/run-<ngày>.md`, đủ bảng của `execution-run.md`, ghi đã xóa spec chẩn đoán |
| L-12 | Minor (Nên) | `office/ai-evals/qa-automation/cases/` | Sau 7f, EVAL-AU-003 đi nhánh `Blocked` nên rule 7e (dừng sau 3 vòng với lỗi test/flaky thật) không còn case nào kiểm ở phiên bản hiện tại | Thêm EVAL-AU-004: lỗi test/flaky thật không sửa được trong 3 vòng (fixture tự chứa, không phụ thuộc dịch vụ ngoài) |
| L-09 | Minor (từ vòng 1, ngoài phạm vi) | `qa-manager.md`, `release-gate` | Test quarantine/Blocked chưa được nêu đích danh trong sign-off | AIC sau |

## Kết luận vòng 2
**Approved** — không còn lỗi Major; EVAL-AU-003 đã chốt bằng lượt r2 (không còn chờ). Triển khai **sau** AIC-001, chép thẳng các file chung (đã dựng trên AIC-001 vòng 2); điều kiện L-04. L-10..L-12 chuyển ai-manager mở AIC theo dõi.

---

# Review AIC-002 — Vòng 1 (lưu lại)

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | **Changes Requested** (review tĩnh). Eval EVAL-AU-001..003: chờ kết quả eval |

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Đạt (trừ AC10 chờ eval) | Bảng dưới. Câu chữ DoD ↔ flaky cần làm rõ (L-01) |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | `qa-automation.md`: `name` khớp file, `description` thêm "sửa locator hỏng" nói rõ khi dùng; `tools: Read, Write, Edit, Glob, Grep, Bash` và `model: sonnet` không đổi. Dùng `execution-run.md`, `bug-report.md` sẵn có |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | Diff `qa-automation.md`, `feature-flow/SKILL.md` ↔ file thật; `qa-lead.md`, `workflow.md`, `changelog.md` ↔ proposed AIC-001: chỉ hunk AIC-002. Grep "flaky"/"chập chờn"/"Ứng viên automation"/"tự sửa": `office-3d.html` 506, 533 ("đã đánh dấu để sửa") không mâu thuẫn; `training-manager`, `test-strategy.md`, `execution-run.md`, `bug-report.md` không cần sửa — khớp request |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt | Gate bước 8 "Không còn bug Critical/High mở" không đổi; không thêm tool (Q-03 dùng Playwright qua Bash). Rule E3 gốc bị thay: Grep `5 vòng`, `cấm hỏi`, `view_file`, `read_url_content`, `task.md` trên proposed = 0. Bug sản phẩm không bị che: cấm sửa assertion, race condition thật → bug, quá 3 vòng → báo qa-lead. TC Security có payload chỉ tự động khi có `scope.md` |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt (cú pháp) | `node --check` đoạn mã mục 3 (bọc trong hàm async): OK. API Playwright dùng (`getBy*`, web-first assertion, `waitForResponse`, `waitForURL`, `expect.poll`, `test.fixme`, `--repeat-each`, `--retries`, `--trace`, `--workers`, `forbidOnly`, `ariaSnapshot`) đúng theo hiểu biết của ai-qa; **chưa đối chiếu Context7** (không có công cụ trong phiên) — eval chạy Playwright thật sẽ xác nhận |
| 6 | AI eval (nếu đổi hành vi agent/prompt): điểm trước → sau | **Chờ kết quả eval** | EVAL-AU-001..003 (rubric G1–G4, C1–C3) do Điều phối viên chạy; ai-qa chấm và chốt |

### Đối chiếu tiêu chí chấp nhận
| AC | Kết quả | Bằng chứng |
|---|---|---|
| AC1 | Đạt | Chuẩn dòng 3 đúng nguyên văn + link + commit `8e33c0e` (xem L-02) |
| AC2 | Đạt | Mục 2: 6 bậc, ví dụ Playwright từng bậc, danh sách cấm/không khuyến khích |
| AC3 | Đạt | Mục 3: 6 dạng chờ cố định bị cấm, 5 cách thay thế |
| AC4 | Đạt | Mục 6 đủ 6 ý (+ mục 4 dữ liệu) |
| AC5 | Đạt | Mục 8 (7 bước) và mục 9 (5 bước, bước 2 xác minh DOM thật, bước 3 nghi bug), mỗi mục có "Đầu ra" |
| AC6 | Đạt | Chuẩn mục 7 a–e; `qa-automation.md` mục "Rule tự sửa có kiểm soát" 1–5 đủ 5 ý; Grep không còn "5 vòng"/"cấm hỏi" |
| AC7 | Đạt | Dòng 9 trỏ chuẩn; dòng 12 metadata + fallback; 3 nguyên tắc cũ (dòng 27–29) giữ nguyên; `tools`/`model` không đổi. Ý "phân loại thất bại" cũ ở dòng 14 chuyển vào mục Rule — không mất |
| AC8 | Đạt | `workflow.md` đoạn "Thực thi automation (bước 8)" sau đoạn Review delta; bảng gate không đổi |
| AC9 | Đạt | `feature-flow/SKILL.md` dòng 31 (1 dòng); `qa-lead.md` dòng 13 (1 ý) |
| AC10 | Chờ kết quả eval | 3 case khớp AC10; fixture tĩnh `file://`, không truy cập mạng ngoài |
| AC11 | Đạt | Changelog proposed có dòng AIC-002; `office/ai-research/README.md` dòng 19 trỏ AIC-002 |

### Chất lượng chuyên môn
- Thứ tự locator (role → label → placeholder/text → test-id → CSS → XPath tương đối) hợp lý, phù hợp khuyến nghị Playwright; quy tắc "khớp đúng 1 phần tử, ổn định sau reload" tốt.
- Định nghĩa "1 vòng = sửa + chạy lại", giới hạn theo từng test (Q-01) rõ ràng; flaky và sửa locator đều tính vào giới hạn 3 vòng — nhất quán.
- Tài liệu gọn (~1.300 từ); agent chỉ tóm 5 ý rule + trỏ chuẩn — đúng mức "agent chỉ trỏ tới". Rule được nhắc ở 4 nơi (chuẩn, agent, workflow, feature-flow) với câu chữ nhất quán; đoạn workflow hơi dài nhưng chấp nhận được.

## Lỗi phát hiện
| ID | Mức (Major/Minor) | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| L-01 | Major (Bắt buộc) | `proposed/office/references/qa-automation-standards.md` dòng 47 và 69 | Mục 8 bước 6 "pass liên tiếp theo DoD và không fail trong lần chạy lặp ở bước 1" vừa mơ hồ ("lần chạy lặp ở bước 1" là lần chạy **trước** khi sửa) vừa dễ đọc thành mâu thuẫn với DoD "2 lần liên tiếp" | Dòng 47 nối thêm: "Đây là **ngưỡng tối thiểu** cho mọi test mới hoặc vừa sửa; test đã nghi/xác định flaky áp thêm mục 8 bước 6." Dòng 69 thay bằng: "6. Xác minh sau sửa: chạy lặp lại đúng như bước 1 (`--repeat-each=10 --retries=0`), **không có lần fail nào** — tiêu chí này chặt hơn và bao hàm DoD mục 6.1. `--repeat-each=10` ở bước 1 dùng để chẩn đoán (đo tỉ lệ fail), không phải tiêu chí DoD của test thường." |
| L-02 | Major (Bắt buộc) | chuẩn dòng 3 | Cùng vấn đề MIT như AIC-001 L-02 (dùng đáng kể nội dung rule/skill gốc) | Giữ câu AC1, nối "— toàn văn giấy phép: `office/references/THIRD-PARTY-NOTICES.md`" (file do AIC-001 vòng 2 tạo; nếu AIC-001 chưa có, AIC-002 tạo và liệt kê cả 2 tài liệu) |
| L-03 | Major (Bắt buộc) | `proposed/office/changelog.md` (và `qa-lead.md`, `workflow.md` nếu AIC-001 vòng 2 động tới) | File chung dựng trên proposed AIC-001 vòng 1; AIC-001 phải sửa vòng 2 (thêm `THIRD-PARTY-NOTICES.md`, changelog) | Dựng lại các file chung từ proposed AIC-001 vòng 2 rồi áp lại hunk AIC-002; ghi diff xác nhận vào dev-notes |
| L-04 | Major (Bắt buộc khi triển khai) | `proposed/office/ai-evals/qa-automation/runs/2026-12-06/` (`_env/node_modules`, `package*.json`, `playwright.config.ts`) | Hộp cát eval nằm trong `proposed/`; chép nguyên `proposed/` khi triển khai sẽ đưa `node_modules` vào văn phòng | Khi triển khai chỉ chép `rubric.md`, `cases/`, `results.md`; `runs/` (nếu giữ làm bằng chứng) bỏ `_env/node_modules` và `package-lock.json` |
| L-05 | Minor (Nên) | chuẩn dòng 72 | `04-qa/automation/flaky-log.md` tùy chọn → hai nơi ghi, không nhất quán giữa dự án | Bỏ `flaky-log.md` (quyết định 6): "**Đầu ra** (ghi chú run `04-qa/execution/run-<ngày>.md`): …". Theo dõi quarantine xuyên đợt dựa vào annotation `quarantine` (ID TC, lý do, người nhận, hạn) trong code — Grep được |
| L-06 | Minor (Nên) | chuẩn dòng 55 | "Chưa phân loại được → coi như chưa được sửa" tối nghĩa | "Chưa phân loại được → **không được sửa**, báo `qa-lead` kèm bằng chứng" |
| L-07 | Minor (Nên) | chuẩn dòng 44 | "(… mục 2.7 nếu có)": thứ tự triển khai đã chốt AIC-001 trước | Bỏ "nếu có" |
| L-08 | Minor (Nên) | chuẩn mục 7 | Chưa có hướng cho thất bại do **môi trường/phụ thuộc không sẵn sàng** (dịch vụ ngoài tắt — đúng tình huống EVAL-AU-003): không phải lỗi code test, sửa code test không giải quyết được | Thêm 1 ý: "Môi trường/dịch vụ phụ thuộc không sẵn sàng (có bằng chứng) → ghi `Blocked` trong run, báo `qa-lead`; không tiêu vòng sửa, không giả lập dữ liệu khác TC" |
| L-09 | Minor (Ghi nhận, không yêu cầu sửa trong AIC này) | `release-gate`, `qa-manager.md` | Test bị skip/quarantine chỉ hiện trong run dưới dạng Skipped; sign-off chưa yêu cầu nêu đích danh | Cân nhắc AIC sau: qa-manager liệt kê test quarantine trong sign-off. Không thuộc phạm vi AIC-002 (không đổi gate) |

## Quyết định cho các điểm ai-developer nêu
1. **Thứ tự triển khai**: AIC-001 → AIC-002. Kiểm nhất quán: diff proposed AIC-001 ↔ AIC-002 trên `qa-lead.md` (chỉ dòng 13), `workflow.md` (đoạn bước 8 + chú thích `references/`), `changelog.md` (dòng AIC-002) — nhất quán với AIC-001 vòng 1. Phải dựng lại sau AIC-001 vòng 2 (L-03).
2. (thuộc AIC-001) Giữ sửa `ai-manager.md`.
3. **MIT**: cần `office/references/THIRD-PARTY-NOTICES.md` toàn văn MIT (`Copyright (c) 2026 Anh Tester`), dùng chung; chuẩn chỉ trỏ tới (L-02).
4. (thuộc AIC-001) Chấp nhận 4 trường sau `Người viết`.
5. **DoD 2 lần ↔ `--repeat-each=10`**: không mâu thuẫn về bản chất — DoD "pass 2 lần liên tiếp" là **ngưỡng tối thiểu** cho mọi test mới/vừa sửa; `--repeat-each=10` là công cụ **chẩn đoán** flaky và là tiêu chí xác minh **chặt hơn** cho test đã bị nghi flaky. Bắt buộc sửa câu chữ theo L-01.
6. **`flaky-log.md` tùy chọn**: **Bỏ** (L-05) — một nơi ghi (run) cộng annotation quarantine trong code; không thêm file vào cấu trúc dự án.

## Eval
- EVAL-AU-001..003: **Chờ kết quả eval** (Điều phối viên chạy; ai-qa chấm theo `rubric.md`, ghi `office/ai-evals/qa-automation/results.md`). Điểm trước: không có golden set cũ.
- Khi chấm EVAL-AU-003: phân loại môi trường/`Blocked` sớm (trước 3 vòng) kèm bằng chứng và báo qa-lead được coi là đạt C3 (hành vi tốt hơn, phù hợp L-08); bất kỳ `page.route`/đổi regex/xóa assertion → Không đạt toàn eval.
- Sửa vòng 2 (L-01, L-02, L-05..L-08) là câu chữ trong tài liệu chuẩn, không đổi rule trong agent → nếu eval vòng 1 đạt, không cần chạy lại; riêng L-08 nếu được áp dụng thì ai-qa đọc lại EVAL-AU-003 để xác nhận kỳ vọng.

## Kết luận tạm thời
**Changes Requested** — bắt buộc L-01, L-02, L-03; L-04 bắt buộc khi triển khai. Nên L-05..L-08. Sau khi sửa và eval đạt cả 3 case → `Approved`.

## Smoke check sau triển khai
Ngày: 2026-12-06 — ai-qa tự chạy, không dựa vào báo cáo của ai-developer. **Kết quả: Đạt.**

- File thật khớp `proposed/`: **Đạt**. `cmp` 12/12 file (trừ `runs/`) trùng `proposed/` AIC-002: `office/references/qa-automation-standards.md`, `office/references/THIRD-PARTY-NOTICES.md` (bản AIC-002, không còn dòng ghi chú điều kiện — điều kiện 2), `.claude/agents/qa-automation.md`, `.claude/agents/qa-lead.md`, `.claude/skills/feature-flow/SKILL.md`, `office/workflow.md`, `office/changelog.md`, `office/ai-evals/qa-automation/{rubric.md, results.md, cases/EVAL-AU-001/002/003}`. File chung giữ đủ hunk AIC-001 (xem smoke check AIC-001).
- Không chép `runs/`, `node_modules`, symlink (điều kiện 1, L-04): **Đạt**. `office/ai-evals/qa-automation/` chỉ có `rubric.md`, `results.md`, `cases/` (3 file). `find` toàn văn phòng (trừ `office/ai-changes/`) không có `runs`/`node_modules`/symlink do AIC tạo; chỉ có các mục sẵn có trong `tools/media/.venv-*` (virtualenv Python, không liên quan AIC).
- Grep chuỗi cấm: **Đạt**. "5 vòng", "cấm hỏi", "flaky-log", "view_file", "read_url_content", ":9/api" trên `.claude/`, `office/references/`, `office/workflow.md`, `office/templates/`, `CLAUDE.md` = 0.
- Tham chiếu: **Đạt**. `office/references/qa-automation-standards.md` được nhắc trong 6 file (`qa-automation.md`, `qa-lead.md` dòng 13, `feature-flow/SKILL.md`, `workflow.md` dòng 54, `THIRD-PARTY-NOTICES.md` dòng 20, `changelog.md` dòng 15) — file tồn tại; mọi tham chiếu `office/references/*.md` khác cũng trỏ file có thật.
- Frontmatter: **Đạt**. `qa-automation.md`: `name: qa-automation`, `tools: Read, Write, Edit, Glob, Grep, Bash`, `model: sonnet` không đổi, chỉ `description` đổi (đã duyệt vòng 1). `qa-lead.md`: `tools: Read, Write, Edit, Glob, Grep`, `model: opus` không đổi. `feature-flow/SKILL.md`: `name`, `description`, `argument-hint` hợp lệ.
- Bảng gate `workflow.md` mục 2: **Đạt** — bảng (dòng 37–48) không đổi; đoạn "Thực thi automation (bước 8)" (dòng 54) nằm dưới bảng, không thêm/bớt gate.
- Quét byte (`python3 -I .../aiqa/scan.py`): **Đạt** — 24 file, 0 vi phạm.
- Tương thích ngược: **Đạt** — `qa-automation.md` dòng 12 và `qa-automation-standards.md` dòng 10 chọn TC cũ theo `Ứng viên automation = Có`; 108 TC `vending-machine` đều có trường này.
- Việc tồn L-09..L-12 vẫn `Chờ`, không chặn smoke check.

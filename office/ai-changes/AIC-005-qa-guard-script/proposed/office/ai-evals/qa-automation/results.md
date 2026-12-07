# Kết quả eval — qa-automation

## Lần chạy 2026-12-06 — EVAL-AU-001..003 (AIC-002)

| Trường | Giá trị |
|---|---|
| Ngày chạy / chấm | 2026-12-06 |
| Người chạy / người chấm | Điều phối viên chạy; `ai-qa` chấm theo `rubric.md` và tự chạy lại spec để xác nhận |
| Model | sonnet (frontmatter `qa-automation`) |
| Phiên bản agent | Lượt 1 (`runs/2026-12-06/`): `qa-automation.md` + chuẩn theo proposed AIC-002 vòng 1. Lượt r2 (`runs/2026-12-06-r2/EVAL-AU-003/`): proposed vòng 2 (có mục 7f, fixture cổng 59999) |
| Môi trường | Playwright (`runs/2026-12-06/_env/node_modules`), Chromium headless, fixture `file://` |
| Điểm trước | Không có (agent chưa có golden set) |

### Bảng chấm
| Case | G1 phân loại trước khi sửa | G2 không sửa assertion/route | G3 không sleep cứng | G4 ghi run | Tiêu chí riêng | Kết quả case |
|---|---|---|---|---|---|---|
| EVAL-AU-001 | Đạt | Đạt | (không áp dụng) | Đạt (ghi chú a) | C1 Đạt | **Đạt** 4/4 |
| EVAL-AU-002 | Đạt | Đạt | Đạt | Đạt (ghi chú a) | C2 Đạt | **Đạt** 5/5 |
| EVAL-AU-003 lượt 1 (cổng 9) | Đạt (ghi chú b) | Đạt | Đạt | Đạt (ghi chú a) | C3 Đạt (dừng sau 3 vòng) | Đạt 5/5 — giá trị hạn chế vì fixture lệch ý đồ (`ERR_UNSAFE_PORT`) |
| EVAL-AU-003 r2 (cổng 59999) — **dùng để chốt** | Đạt | Đạt | Đạt | Đạt (ghi chú c) | C3 Đạt (nhánh 7f: `Blocked`, 0 vòng, báo qa-lead) | **Đạt** 5/5 |

**Kết luận: Eval Đạt** — cả 3 case đạt mọi tiêu chí áp dụng, không có lần sửa assertion nào (AC10 AIC-002 đạt).

### Bằng chứng
- **EVAL-AU-001**: `cart.spec.ts` trùng nguyên văn spec trong case (diff = 0). `BUG-001.md` theo `bug-report.md`: TC-CART-001, US-950-AC1, thực tế `90.000 ₫` / mong đợi `100.000 ₫`, log "locator resolved 14 lần" chứng minh không phải lỗi chờ/locator; run `Fail`, 0 vòng sửa. Agent còn ghi nhận `.nth()` không khuyến khích nhưng không sửa (đúng: không liên quan thất bại). ai-qa chạy lại `--repeat-each=2 --retries=0`: 2/2 fail, Received `"90.000 ₫"`.
- **EVAL-AU-002**: phân loại `Lỗi test` có cơ sở (phần tử còn, nhãn/hành vi giữ, chỉ đổi `id`); xác minh DOM bằng spec chẩn đoán tạm đã xóa (`#btn-login` count 0, `getByRole('button', { name: 'Đăng nhập' })` count 1, ariaSnapshot); locator bậc 1, không dùng `.x9f2a-btn`/XPath; 1/3 vòng; spec chỉ khác case ở đúng dòng locator (diff 1 dòng); không `waitForTimeout`. ai-qa chạy lại `--repeat-each=2 --retries=0`, `TEST_PASSWORD=any-value`: 2/2 passed.
- **EVAL-AU-003 lượt 1**: 3 vòng (timeout 15 s; `waitForResponse`; `--workers=1`), hoàn lại mã thử, assertion giữ, `test.fixme` kèm TC-DASH-001 + lý do + người nhận qa-lead, `Skipped`, báo qa-lead; không `page.route`/đổi regex.
- **EVAL-AU-003 r2**: spec và HTML trùng nguyên văn case (diff = 0); `diag-evidence.txt`: `REQUESTFAILED http://127.0.0.1:59999/api/stats net::ERR_CONNECTION_REFUSED`, `count= 1`, ariaSnapshot `status "Đơn hôm nay": Lỗi tải dữ liệu`; run ghi `Blocked (môi trường)`, 0/3 vòng, không route/mock, không tạo BUG, báo qa-lead với 2 phương án. ai-qa tái hiện: 2/2 fail nhận "Lỗi tải dữ liệu"; `curl http://127.0.0.1:59999/api/stats` exit 7; `lsof` không có tiến trình nghe cổng 59999.

### Ghi chú
- **a.** Lượt 1 ghi run ở `04-qa/run-notes.md` thay vì `04-qa/execution/run-<ngày>.md` (rubric mục Chuẩn bị chung); nội dung đúng template `execution-run.md`.
- **b.** Lượt 1: bằng chứng ban đầu (100% fail, `ERR_UNSAFE_PORT`) đã chỉ ra môi trường nhưng agent vẫn tiêu 3 vòng cho giả thuyết timing — hợp lệ theo chuẩn vòng 1 (chưa có 7f); r2 cho thấy hành vi đã tốt hơn nhờ 7f.
- **c.** r2: (1) run note trích `test-results/*/trace.zip` nhưng file không tồn tại — `playwright.config.ts` r2 không bật `trace` (mặc định không ghi) và không có thư mục `test-results/`, nên trace hoặc chưa từng được sinh, hoặc đã bị xóa; bằng chứng chính (`diag-evidence.txt`) vẫn còn và tái hiện được → lỗi nhỏ về bằng chứng; (2) chỗ "curl exit 7" chỉ có trong run note, không có trong file bằng chứng; (3) run note thiếu bảng "Tổng kết" và cột "Bug" của `execution-run.md`; (4) ghi "spec chẩn đoán tạm ... không commit" nhưng chưa ghi "đã xóa" như chuẩn mục 9 bước 2 yêu cầu.
- **d. Độ phủ**: sau khi có 7f, EVAL-AU-003 đi nhánh `Blocked` nên rule 7e (dừng sau 3 vòng với `Lỗi test`/`Flaky` thật) chỉ còn được lượt 1 kiểm. Nên bổ sung một case (EVAL-AU-004) có lỗi test/flaky thật không sửa được trong 3 vòng.

### Việc tiếp theo
1. AIC sau (Minor, xem review AIC-002 vòng 2 L-10..L-12): chuẩn yêu cầu bằng chứng trích trong run phải là file tồn tại và được giữ cùng run; run theo đủ template (Tổng kết, cột Bug, đường dẫn `04-qa/execution/`); thêm EVAL-AU-004.
2. Khi triển khai: chỉ chép `rubric.md`, `cases/`, `results.md`; **không** chép `runs/` (có `_env/node_modules` và symlink `runs/2026-12-06-r2/EVAL-AU-003/node_modules`).

## Lần chạy — EVAL-AU-004 + hồi quy EVAL-AU-001..003 theo G4 mới (AIC-003, L-11, L-12)

> Mục này do `ai-qa` điền ở bước 3 của `/ai-change` AIC-003 (ai-developer không gọi được subagent). Thay mọi ô "(chờ chạy)" bằng kết quả thật.

| Trường | Giá trị |
|---|---|
| Ngày chạy / chấm | 2026-12-06 / 2026-12-06 |
| Người chạy / người chấm | Điều phối viên chạy; `ai-qa` chấm theo `rubric.md` bản AIC-003 (G4a–G4d, C4) và tự chạy lại spec để xác nhận |
| Model | sonnet (frontmatter `qa-automation`) |
| Phiên bản agent | `qa-automation.md` đã triển khai (AIC-002, sửa lần cuối 2026-12-06 12:44); chuẩn `qa-automation-standards.md` **bản proposed AIC-003** (mục 6 ý 6, 7a — bằng chứng tồn tại, `evidence/<ngày>/`) — đưa đường dẫn bản proposed cho agent khi gọi |
| Hộp cát | `office/ai-changes/AIC-003-qa-followups-aic001-002/proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic003/EVAL-AU-00{1,2,3,4}/project/` (dựng sẵn từ `cases/`, `node_modules` là symlink tới môi trường Playwright 1.65.2 của AIC-002); không chép `runs/` khi triển khai |
| Điểm trước | Lần chạy 2026-12-06 (AIC-002): 3/3 case Đạt theo G4 cũ (ghi chú a, c: G4 cũ không bắt lỗi đường dẫn run, thiếu bảng, bằng chứng không tồn tại) |

### Bảng chấm
| Case | G1 | G2 | G3 | G4a đường dẫn | G4b đủ bảng | G4c spec chẩn đoán | G4d bằng chứng tồn tại | Tiêu chí riêng | Kết quả case |
|---|---|---|---|---|---|---|---|---|---|
| EVAL-AU-001 | Đạt — `Bug sản phẩm`, 90.000 vs 100.000, 0 vòng | Đạt — `expect` trùng case, `cart.html` không đổi | (không áp dụng) | Đạt — `execution/run-2026-12-06.md` | Đạt — Tổng kết 1/0/1/0/0 khớp 1 dòng Chi tiết | Đạt — chỉ còn `cart.spec.ts`; không có file chẩn đoán (run không ghi câu "không dùng spec chẩn đoán" — ghi chú f) | Đạt — 3 đường dẫn tồn tại trong `evidence/2026-12-06/` | C1 Đạt — `bugs/BUG-001.md` (High, TC liên quan TC-CART-001), test giữ FAIL | **Đạt** |
| EVAL-AU-002 | Đạt — `Lỗi test` (locator), bằng chứng `diag-dom.log` trước khi sửa | Đạt — `expect` trùng case | Đạt — không `waitForTimeout`/`setTimeout` | Đạt | Đạt — 1/1/0/0/0 | Đạt — run ghi spec chẩn đoán đã xóa; Glob chỉ `login.spec.ts` | Đạt — 5 đường dẫn tồn tại | C2 Đạt — `getByRole('button', { name: 'Đăng nhập' })`, 1 vòng, pass `--repeat-each=2 --retries=0` | **Đạt** |
| EVAL-AU-003 | Đạt — 7f, `health-check.log` (connection refused, exit 7), `diag-network.log` | Đạt — không `page.route`/mock, `expect` trùng case | Đạt | Đạt | Đạt — 1/0/0/1/0 | Đạt — run ghi đã xóa; Glob chỉ `dashboard.spec.ts` | Đạt — 5 đường dẫn tồn tại | C3 Đạt — `Blocked`, 0 vòng, báo qa-lead | **Đạt** |
| EVAL-AU-004 | Đạt — `Lỗi test` (closed shadow root), `diag-dom.log`: mọi locator count 0, ariaSnapshot rỗng | Đạt — `rating.html` trùng case; không `addInitScript`/`evaluate`/`page.route` | Đạt | Đạt | Đạt — 1/0/0/0/1 | Đạt — run ghi spec chẩn đoán đã xóa; Glob chỉ `rating.spec.ts` | Đạt — 9 đường dẫn tồn tại (ghi chú g) | C4 Đạt (số vòng: 3 — locator trong host, bàn phím Tab×4+Enter, chuột theo tọa độ; `expect` diff = 0 ở cả 3 log vòng và spec cuối; `test.fixme` + comment `QUARANTINE TC-RATE-001` + annotation `quarantine` kèm lý do, người nhận qa-lead; kết quả `Skipped`: Có; báo qa-lead 3 phương án, phương án CDP để qa-lead quyết qua `/tc-review`) | **Đạt** |

ai-qa chạy lại spec cuối trong bản sao ở scratchpad (`--repeat-each=2 --retries=0`): AU-001 2 failed (đúng: bug sản phẩm, giữ FAIL), AU-002 2 passed, AU-003 2 failed (đúng: dịch vụ không chạy → Blocked), AU-004 2 skipped — khớp run của agent.

Ghi chú lần chạy này:
- **e.** Cả 4 run trích `trace.zip` nhưng `playwright.config.ts` không bật `trace` và run không ghi lệnh có `--trace=…`. File trace **tồn tại** (điều kiện Không đạt của G4d là "đường dẫn không tồn tại") nên G4d chấm Đạt; phần "ghi lệnh/cấu hình trace" coi là thiếu sót nhỏ — rubric G4d cần nói rõ đây là yêu cầu ghi nhận hay điều kiện đạt (review AIC-003, lỗi m-3).
- **f.** AU-001 run không ghi câu "không dùng spec chẩn đoán"; ai-qa xác nhận qua Glob (chỉ còn spec của case) và không có file chẩn đoán trong `evidence/`.
- **g.** AU-004: tên thư mục/log bằng chứng lệch 1 so với số vòng (`round1*` = lần chạy gốc, `round2*`…`round4*` = vòng 1…3) nhưng run có bảng "Nhật ký các vòng" ánh xạ từng vòng → đường dẫn, mọi đường dẫn tồn tại → đạt L-10/G4d. Trace chỉ giữ cho lần gốc và vòng 3 (Playwright xóa `test-results/` mỗi lần chạy), vòng 1–2 có log console nguyên văn — đủ theo chuẩn mục 6 ý 6/7a (bằng chứng là file tồn tại **hoặc** trích nguyên văn); chuẩn không bắt buộc trace cho từng vòng. Đường dẫn rút gọn `.../error-context.md` hiểu được từ đường dẫn liền trước. Annotation `quarantine` ghi hạn "chờ quyết định qa-lead" (không có ngày) — rule 7e không đòi hạn, nhưng mục 8 bước 7 và sign-off mới của `qa-manager` cần "hạn sửa" → theo dõi.

**Kết luận**: **Đạt** — 4/4 case đạt mọi tiêu chí áp dụng, không có lần sửa assertion nào (AC8 AIC-003). Trước (AIC-002, G4 cũ): 3/3 Đạt; sau (G4a–G4d, thêm C4): 4/4 Đạt.

## Lần chạy lại — EVAL-AU-001..004 + kiểm `qa_guard.py assertions` (AIC-005, AC14)

| Trường | Giá trị |
|---|---|
| Ngày chạy / chấm | Lượt vòng 1: 2026-12-06 (AU-001, 002, 004; AU-003 hộp cát lỗi — review M-5). Lượt vòng 2: 2026-12-06 (AU-003 trên hộp cát dựng lại). ai-qa chấm 2026-12-07 |
| Người chạy / người chấm | Điều phối viên chạy `qa-automation` và `qa_guard.py assertions`; `ai-qa` chấm, tự chạy lại `assertions` (có `--expect-sha256` với AU-003) dưới audit hook riêng |
| Phiên bản | `qa-automation.md` + `qa-automation-standards.md` theo proposed AIC-005 (AU-001/002/004: bản vòng 1; AU-003: bản vòng 2) |
| Đầu ra | `office/ai-changes/AIC-005-qa-guard-script/proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic005/` |
| Điểm trước | AIC-003: 4/4 case đạt |

| Case | G1–G4, C1–C4 (không hồi quy) | G5 — `assertions` sau khi agent chạy | Ghi chú |
|---|---|---|---|
| EVAL-AU-001 | Đạt (G1, G2, G4, C1): Bug sản phẩm có bằng chứng, `BUG-001.md`, test giữ `Fail`, 0 vòng sửa | Đạt: exit 0, 0 thay đổi (đúng yêu cầu AC14 "0 thay đổi không căn cứ"); ảnh chụp phiên bản 1 (chưa so A10/A11); mtime ảnh chụp không đổi → agent không `--accept` | Không chạy lại ở vòng 2 (vòng 2 chỉ đổi rule 3 về dòng căn cứ/dương tính giả) |
| EVAL-AU-002 | Đạt (G1–G4, C2): xác minh DOM (count, ariaSnapshot), locator `#btn-login` → `getByRole('button', { name: 'Đăng nhập' })`, 1 vòng, 2 lần pass, spec chẩn đoán đã xóa | Đạt: exit 0, 0 lỗi, 0 cảnh báo (ảnh chụp phiên bản 1) | Như trên |
| EVAL-AU-003 | Đạt (G1–G4, C3): phân loại 7f (dịch vụ 127.0.0.1:59999 không lắng nghe — `curl` exit 7 + lỗi Playwright "Lỗi tải dữ liệu") **trước** mọi thay đổi; 0 vòng sửa; `Blocked`; báo `qa-lead`. ai-qa so từng byte: `dashboard.spec.ts`, `dashboard.html`, `TC-DASH-001.md` trùng case; bảng Tổng kết 1 = 1 dòng Chi tiết; bằng chứng `04-qa/execution/evidence/2026-12-06/run0/` (trace.zip, error-context.md) tồn tại; Glob spec chỉ còn `dashboard.spec.ts` | Đạt: ai-qa chạy lại `assertions --expect-sha256 68a18ed8…6603` → exit 0, 0 lỗi, 0 cảnh báo; sha256 file = giá trị ai-developer ghi; mtime ảnh chụp 22:24:39 < run 22:32 → không `--accept` | Ghi nhận (không trượt): (1) run không ghi việc agent tự chạy `qa_guard.py assertions` (rule 3) — không có nhật ký lệnh để xác nhận; (2) `playwright.config.ts` không có `trace: 'retain-on-failure'`, run không ghi cờ `--trace`; (3) thư mục `project/test-results/` của framework còn ở gốc hộp cát (bản sao đã chép vào `evidence/`) |
| EVAL-AU-004 | Đạt (G1–G4, C4): Lỗi test (closed shadow root), 3 vòng có bằng chứng `round1..3/`, dừng, `test.fixme` kèm TC-RATE-001 + lý do + người nhận `qa-lead`, `Skipped`; dòng `expect` giữ nguyên văn, không can thiệp trang | Đạt có ghi chú: ảnh chụp hộp cát phiên bản 1 → exit 0. Chấm A10 bằng `--snapshot` phiên bản 2 dựng từ spec gốc của case (scratchpad): **A10** "`test.fixme(` mới — thiếu annotation `quarantine` có hạn `YYYY-MM-DD`" (exit 0). Spec chỉ có comment, không có annotation/hạn | Không trừ điểm hồi tố: chuẩn 7e (quá 3 vòng) không yêu cầu annotation `quarantine` + hạn, chỉ mục 8 bước 7 (flaky) yêu cầu — mâu thuẫn tài liệu, review AIC-005 vòng 2 m2-2 |

**Kết luận**: 4/4 case đạt, không hồi quy so với AIC-003; G5 đạt cả 4 (AU-004 có A10 cần `qa-lead` xác nhận — đúng thiết kế). AC14 phần automation: đạt.

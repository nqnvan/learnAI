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

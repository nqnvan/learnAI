# Baseline — pilot qa-vending-machine (dữ liệu 2026-12-06)

| Trường | Giá trị |
|---|---|
| Dự án | `projects/vending-machine` (chỉ đọc) |
| Thời điểm dữ liệu | 2026-12-06 — trước khi AIC-001…005 được áp vào dự án (TC viết trước cổng tự kiểm, chưa có automation) |
| Người đo | ai-developer (AIC-004, bước phát triển); `ai-qa` đếm lại độc lập ≥ 3 chỉ số ở bước review |
| Lệnh | `python3 -I tools/qa-metrics/collect.py projects/vending-machine` (exit 0) — chạy bằng bản proposed `office/ai-changes/AIC-004-qa-pilot-metrics-vending-machine/proposed/tools/qa-metrics/collect.py` |
| Không đổi dự án | Danh sách file + mtime + kích thước của `projects/vending-machine` (157 mục, trừ nội dung `.secrets/`) trước/sau khi chạy: trùng nhau |

## Giá trị
| Mã | Chỉ số | Baseline | Tử / mẫu | Bằng chứng |
|---|---|---|---|---|
| M1 | Tỉ lệ TC bị trả review | **0.0%** | 0 / 70 | Không có "Changes Requested" trong `04-qa/reviews/2026-12-06-lead-review.md` và `2026-12-06-manager-review.md` (Grep đếm = 0 cả hai); không TC nào ở trạng thái `Changes Requested` (108 TC: 30 `Approved`, 37 `Approved (lead)`, 41 `In Review`). Kết luận vòng 1: `lead-review.md:2` "Approved (lead) cho 67 TC P1 Ready (đã sửa trực tiếp …)"; vòng 2: `manager-review.md:2` "Approved cho 30/30 TC smoke" |
| M2 | Tỉ lệ TC bị reviewer sửa trực tiếp | **15.7%** | 11 / 70 | `lead-review.md`: dòng 48 (TC-TYP-004), 50 (TC-TYP-005, TC-SUP-005, TC-SIN-017), 51 (TC-SOUT-007, TC-SOUT-014), 52 (TC-SCOPE-003), 78 (TC-SIN-021, TC-SOUT-009, TC-STK-003, TC-STK-005) — ô "Xử lý" ghi "Đã sửa"/"Đã thêm". Đối chiếu `lead-review.md:191` (Lịch sử): "sửa nội dung 14 file" = 11 TC trên + 3 file không phải TC (DS `realistic-dataset.md`, `long-strings.md`, `README.md`). Mẫu 70 = 67 TC đã review (30 + 37) + 3 TC P2 `In Review` bị sửa (SIN-017, SUP-005, TYP-005). Riêng 67 TC P1: 8/67 = 11.9% (tham khảo) |
| M3 | Vi phạm cổng tự kiểm phát hiện sau `In Review` | **N/A** — TC viết trước cổng tự kiểm AIC-001: `04-qa/test-cases/_traceability.md` không có mục `## Tự kiểm` (Grep "Tự kiểm" = 0) | — | Tham chiếu cùng quy tắc từ khóa: **0** / 9 dòng nhận xét Must/Should (`lead-review.md:77–84`: 6 Must + 2 Should; `manager-review.md:45`: 1 Should) — không dòng nào khớp từ khóa 5 tiêu chí (các lỗi lead nêu là số kỳ vọng sai dấu, thiếu biến thể dữ liệu, vượt ủy quyền, thiếu bước "không Submit") |
| M4 | Flaky rate | **N/A** — chưa có `04-qa/automation/` và chưa có `run-*.md` | — | `ls projects/vending-machine/04-qa` = `execution, reviews, test-cases, test-data, test-plan.md, test-strategy.md`; `manager-review.md:13` "Ứng viên automation — không áp dụng đợt này (A-08)" |
| M5 | Thay đổi assertion không có căn cứ | **N/A** — chưa có automation; công cụ AIC-005 chưa triển khai | — | Như M4 |
| M6 | Bug lọt (proxy) | **84.6%** | 11 / 13 | 13 phát hiện = dòng bảng `04-qa/execution/results.md` có ô Kết quả là FAIL/BUG/mức độ: dòng 7, 14, 15, 19, 20, 21, 27, 28, 29, 30, 33, 42, 45. Trỏ TC `Approved`: dòng 21 (TC-SOUT-007, FAIL so với A-16), 33 (TC-SOUT-016, FAIL nghi High). Ngoài TC Approved: 9 dòng "Quan sát…" không có TC, dòng 29 (TC-RET-004 chỉ `Approved (lead)`, chạy "mở rộng"), dòng 30 (kết luận sơ bộ O-03). Không có `04-qa/bugs/`. Bảng "Phát hiện" B-01…B-14 của `assessment-report.md:22–37` là bản tổng hợp cùng các quan sát, không có cột Kết quả → không đếm (tránh đếm trùng). Khoảng độ nhạy 64–85% tùy cách đơn vị hóa: xem đoạn "Độ nhạy M6" dưới bảng |
| M6b | Bug lọt sau release | **N/A** — chưa có `05-release/` (chưa Go/No-Go; `assessment-report.md:8` "chưa chốt Go/No-Go") | — | — |
| M7 | Tuân thủ cấu trúc đầu ra | **0/2 đạt** (1 N/A) | — | (1) run theo `execution-run.md`: **Không** — `04-qa/execution/` có `results.md`, `2026-12-06-interim-report.md`, `assessment-report.md`, không có `run-<ngày>.md` (không có bảng Tổng kết, cột Bug); (2) bug theo `bug-report.md`: **Không** — 0 file `BUG-*.md` trong khi có 13 phát hiện (M6) / 14 mục B-xx; (3) bằng chứng trích dẫn tồn tại: **N/A** — không có `run-*.md` |
| M8 | Thời gian/chi phí | **Một phần** | — | **Số vòng** (từ file): viết TC 1 lượt (`_traceability.md:3` "Cập nhật: 2026-12-06 (qa-test-designer)"); review vòng 1 (qa-lead) 1 lần, sửa trực tiếp, không trả về (`lead-review.md:2`, `:191`); review vòng 2 (qa-manager) 1 lần, 30/30 `Approved` (`manager-review.md:2`); thực thi 1 đợt thủ công, người chạy là Điều phối viên trên trình duyệt (`assessment-report.md:2`); automation: không có. **Thời gian bắt đầu/kết thúc, số lượt subagent, token/chi phí: N/A** — không được ghi trong file dự án hay nhật ký nào ngày 2026-12-06; không suy đoán |

### Độ nhạy M6 (chốt cùng baseline — AIC-004 review vòng 1, M-2)
Số chính của M6 là **số công cụ in (84.6%, 11/13)**: quy tắc cơ học, tái lập được, dùng nguyên cho mọi lần đo sau. Nhưng quy tắc đếm theo **dòng** của bảng có cột `Kết quả`, nên giá trị phụ thuộc cách ghi kết quả. Cùng dữ liệu, đổi cách đơn vị hóa "phát hiện" cho khoảng **64–85%**:

| Cách đếm | M6 | Chênh so với số chính | Căn cứ (`projects/vending-machine/04-qa/execution/`) |
|---|---|---|---|
| Quy tắc công cụ (số chính) | **84.6%** (11/13) | — | Bảng trên |
| Đếm thêm dòng Kết quả `PASS (…)` có lỗi ở cột Ghi chú | 68.8% (11/16) | +3 phát hiện, cả 3 trong TC `Approved` | `results.md:8` (TC-SIN-004 "PASS (có lệch thao tác)" — một item không thêm 2 lần vào phiếu = B-06 Medium), `:35` (TC-SOUT-015 "PASS (hạ mức)" — thiếu validation tại ô = B-11 Low), `:44` (TC-SCOPE-003 "PASS (lưu ý)" — thiếu route guard = B-05, O-21 Medium) |
| Theo danh sách đã khử trùng B-01…B-14 | 64.3% (9/14) | Trong TC `Approved`: B-01 (SOUT-016), B-04 (SOUT-007/027), B-05 (SCOPE-003), B-06 (SIN-004), B-11 (SOUT-015) = 5; ngoài = 9 | `assessment-report.md:22–37`, ánh xạ TC bằng tay (ai-qa, `review.md` AIC-004 vòng 1) |

Nguồn lệch của quy tắc dòng:
- **Đếm trùng**: một phát hiện ghi ở 2 dòng được đếm 2 lần — `results.md:19` ↔ `:42` (dòng nháp lạ ở form Stock Out = B-10), `:7` ↔ `:14` (số phiếu/thời điểm theo ngày tạo = B-12), `:29` ↔ `:30` (Stock History/Write Off = B-02).
- **Sót**: phát hiện chỉ có trong `assessment-report.md` (bảng không có cột `Kết quả`) không được đếm — B-07, B-08, B-13.
- **Loại**: dòng `PASS (…)` có lỗi trong Ghi chú (`:8`, `:35`, `:44`) không được đếm.

Quy tắc dùng khi so sánh: báo cáo kết thúc tính M6 của đợt sau bằng **cùng quy tắc công cụ** và nêu cả khoảng độ nhạy (tính lại 2 cách trên cho đợt sau nếu dữ liệu cho phép). Nếu đợt sau ghi phát hiện thành `BUG-*.md` đã khử trùng thay vì bảng kết quả, M6 có thể giảm chỉ vì **đổi định dạng ghi** — không được diễn giải thành "ít bug lọt hơn"; so sánh đúng là với cách đếm theo danh sách khử trùng (64.3%).

## Ghi chú quan sát (cho phòng QA — không phải việc của AIC-004, không sửa hộ)
- Kết quả thực thi chưa theo `run-<ngày>.md`, phát hiện chưa thành `BUG-*.md` (M7), lead review sửa trực tiếp TC thay vì trả về (M2) — các điểm này là số liệu baseline, sẽ được so ở báo cáo kết thúc.
- Thực thi do Điều phối viên chạy trực tiếp thay vì giao `qa-manual-tester`: không thuộc phạm vi chỉ số, ghi lại để `ai-qa` xem xét khi viết báo cáo.

## Cách đếm lại độc lập (cho ai-qa, AC2)
- **M1**: Grep `Changes Requested` trong `projects/vending-machine/04-qa/reviews/` (đếm = 0); Grep `^- \*\*Trạng thái review\*\*:` trong `04-qa/test-cases/TC-*.md`, đếm theo giá trị (`Approved —` 30, `Approved (lead)` 37, `In Review` 41).
- **M2**: đọc `lead-review.md` mục 2 (dòng 46–56) và mục 4 (dòng 74–87), liệt kê TC ở dòng có "Đã sửa"/"Đã thêm" trong cột Xử lý; đối chiếu dòng 191; đọc trạng thái 11 TC đó (8 P1 `Approved`/`Approved (lead)`, 3 P2 `In Review`).
- **M6**: đọc bảng `execution/results.md` (dòng 2–46), đánh dấu dòng có Kết quả FAIL/BUG/mức độ; với dòng có ID TC, đọc trạng thái TC.
- **M7**: Glob `04-qa/execution/run-*.md` (0), `04-qa/bugs/BUG-*.md` (0).

## Phụ lục — đầu ra công cụ nguyên văn (2026-12-06; chạy lại bằng bản vòng 2 — sửa symlink M-1, M4 m-3, `--since` m-4, dòng M3 không khớp m-5: **số liệu M1–M7 không đổi**, chỉ khác dòng chi tiết M3 và dòng "Bỏ qua")

````markdown
# qa-metrics — vending-machine

| Mã | Chỉ số | Giá trị | Tử / mẫu | Ghi chú |
|---|---|---|---|---|
| M1 | Tỉ lệ TC bị trả review | 0.0% | 0 / 70 |  |
| M2 | Tỉ lệ TC bị reviewer sửa trực tiếp | 15.7% | 11 / 70 |  |
| M3 | Vi phạm cổng tự kiểm phát hiện sau In Review | N/A |  | _traceability.md không có mục '## Tự kiểm' (TC viết trước cổng tự kiểm AIC-001); tham chiếu theo bảng từ khóa: 0 dòng |
| M4 | Flaky rate | N/A |  | chưa có 04-qa/automation/ |
| M5 | Thay đổi assertion không có căn cứ | N/A |  | cần báo cáo qa_guard.py assertions (AIC-005); chưa triển khai |
| M6 | Bug lọt (proxy: phát hiện ngoài TC Approved) | 84.6% | 11 / 13 |  |
| M6b | Bug lọt sau release | N/A |  | chưa có 05-release/ (chưa release) |
| M7 | Tuân thủ cấu trúc đầu ra | 0/2 đạt |  | run-<ngày>.md theo execution-run.md: Không (0 file run-*.md; 3 file khác trong execution/); bugs/BUG-*.md theo bug-report.md: Không (0 file BUG, 13 phát hiện); bằng chứng trích dẫn tồn tại: N/A (không có run-*.md) |

M8 (thời gian/chi phí): lấy từ `log.md` của pilot, không đo từ dự án.

## Chi tiết đếm
- TC: 108 file; trạng thái: {'approved': 30, 'approved_lead': 37, 'in_review': 41}
- File review đã đọc: 04-qa/reviews/2026-12-06-lead-review.md, 04-qa/reviews/2026-12-06-manager-review.md
- TC được review (mẫu M1/M2): 70
- M1 (Changes Requested): (không có)
- M2 (reviewer đã sửa trực tiếp): TC-SCOPE-003 @ 04-qa/reviews/2026-12-06-lead-review.md:52, TC-SIN-017 @ 04-qa/reviews/2026-12-06-lead-review.md:50, TC-SIN-021 @ 04-qa/reviews/2026-12-06-lead-review.md:78, TC-SOUT-007 @ 04-qa/reviews/2026-12-06-lead-review.md:51, TC-SOUT-009 @ 04-qa/reviews/2026-12-06-lead-review.md:78, TC-SOUT-014 @ 04-qa/reviews/2026-12-06-lead-review.md:51, TC-STK-003 @ 04-qa/reviews/2026-12-06-lead-review.md:78, TC-STK-005 @ 04-qa/reviews/2026-12-06-lead-review.md:78, TC-SUP-005 @ 04-qa/reviews/2026-12-06-lead-review.md:50, TC-TYP-004 @ 04-qa/reviews/2026-12-06-lead-review.md:48, TC-TYP-005 @ 04-qa/reviews/2026-12-06-lead-review.md:50
- M3: dòng nhận xét Must/Should: 9; khớp từ khóa: (không có); không khớp (ai-qa rà tay): 04-qa/reviews/2026-12-06-lead-review.md:77→TK?, 04-qa/reviews/2026-12-06-lead-review.md:78→TK?, 04-qa/reviews/2026-12-06-lead-review.md:79→TK?, 04-qa/reviews/2026-12-06-lead-review.md:80→TK?, 04-qa/reviews/2026-12-06-lead-review.md:81→TK?, 04-qa/reviews/2026-12-06-lead-review.md:82→TK?, 04-qa/reviews/2026-12-06-lead-review.md:83→TK?, 04-qa/reviews/2026-12-06-lead-review.md:84→TK?, 04-qa/reviews/2026-12-06-manager-review.md:45→TK?
- Mục Tự kiểm: không có
- File thực thi đã đọc: 04-qa/execution/2026-12-06-interim-report.md, 04-qa/execution/assessment-report.md, 04-qa/execution/results.md; run-*.md: (không có); BUG-*.md: (không có)
- M6 phát hiện (13):
  - 04-qa/execution/results.md:7 — Nghi bug thấp — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:14 — Thấp — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:15 — Thấp — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:19 — Trung bình — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:20 — Thấp — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:21 — FAIL so với giả định A-16 — TC: TC-SOUT-007 — trong TC Approved
  - 04-qa/execution/results.md:27 — Trung bình — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:28 — Thấp — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:29 — PASS chức năng / BUG hiển thị — TC: TC-RET-004 — NGOÀI TC Approved
  - 04-qa/execution/results.md:30 — Medium–High (UX/đối soát) — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:33 — FAIL (nghi High) — TC: TC-SOUT-016 — trong TC Approved
  - 04-qa/execution/results.md:42 — Thấp — TC: (không) — NGOÀI TC Approved
  - 04-qa/execution/results.md:45 — Thấp–TB — TC: (không) — NGOÀI TC Approved
- Bỏ qua (không đọc, không theo): (không); không đi vào: .git, .qa-guard, .secrets, node_modules
````

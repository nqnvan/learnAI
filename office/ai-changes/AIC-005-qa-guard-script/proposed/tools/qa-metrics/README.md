# tools/qa-metrics — thu thập chỉ số pilot QA (AIC-004)

Công cụ nội bộ của Phòng AI. Đọc file của một dự án và in chỉ số M1–M7 của pilot đo hiệu quả quy trình QA (định nghĩa đầy đủ: `office/ai-evals/pilots/qa-vending-machine/README.md`). M8 (thời gian/chi phí) không đo từ dự án mà lấy từ `log.md` của pilot.

## Cách chạy
Từ thư mục gốc văn phòng:
```
python3 -I tools/qa-metrics/collect.py projects/<tên-dự-án>          # bảng Markdown
python3 -I tools/qa-metrics/collect.py projects/<tên-dự-án> --json   # JSON (để so sánh giữa các lần đo)
python3 -I tools/qa-metrics/collect.py projects/<tên-dự-án> --since 2026-12-20   # chỉ một đợt (M1–M3)
```
- `--since YYYY-MM-DD` (tùy chọn, dạng `--since=…` cũng được): M1–M3 chỉ tính file `04-qa/reviews/*.md` có **ngày đầu tên** ≥ ngày đó (file không có ngày đầu tên bị loại, liệt kê ở "File review ngoài đợt"), và mẫu số chỉ gồm TC có ID xuất hiện trong các file đó. M4–M7 không lọc. Dùng cho "Đợt so sánh" của pilot (README pilot mục "Cách đo" bước 3).
- Python 3, chỉ thư viện chuẩn (`json`, `os`, `re`, `stat`, `sys`); chạy với `-I` (cô lập, không nạp module từ thư mục hiện hành).
- Exit code: `0` = đã in kết quả; `2` = sai cách dùng (cờ lạ, `--since` sai dạng) hoặc thư mục không có `04-qa/` (kể cả `04-qa` là symlink).
- Ai chạy: `ai-qa` hoặc Điều phối viên (có Bash). Kết quả dán vào `baseline.md`/`report-<ngày>.md` của pilot — công cụ **không** tự ghi file.

## An toàn (chỉ đọc)
- Không ghi, xóa, đổi tên file nào; không gọi mạng; không chạy tiến trình con.
- Chỉ đọc các nguồn cố định: `04-qa/test-cases/TC-*.md`, `04-qa/test-cases/_traceability.md`, `04-qa/reviews/*.md`, `04-qa/execution/*.md` (và kiểm sự tồn tại của file bằng chứng được trích), `04-qa/bugs/BUG-*.md`, `04-qa/automation/**` (file văn bản, tìm annotation `quarantine`), sự tồn tại của `05-release/`.
- Không bao giờ đi vào `.secrets/`, `node_modules/`, `.git/`, `.qa-guard/`; bỏ qua file/thư mục có tên chứa `credential`, `secret`, `password`, `passwd`, `token`, `apikey`/`api-key`, hoặc đuôi `.env`, `.pem`, `.key`.
- **Không theo symlink.** Trước khi mở hoặc `stat` bất kỳ đường dẫn nào (file nguồn, thư mục nguồn, `_traceability.md`, `automation/`, `05-release/`, **ứng viên bằng chứng** của M7), công cụ kiểm từng thành phần từ gốc dự án: tên thuộc danh sách cấm → bỏ (kiểm tên **trước** khi `lstat`, nên không `stat` vào bên trong `.secrets/`); thành phần là symlink → bỏ; cuối cùng `realpath` phải nằm trong `realpath` của thư mục dự án và không chứa thành phần cấm. Loại đường dẫn (file/thư mục/tồn tại) kiểm bằng `lstat`; thư mục được duyệt bằng `os.scandir` với `is_dir`/`is_file(follow_symlinks=False)` nên không `stat` đích của symlink (AIC-005: bỏ `os.walk` và `os.path.isdir`). File được mở bằng `O_NOFOLLOW`. Thư mục dự án truyền vào được chuẩn hóa bằng `realpath` (truyền qua symlink vẫn chạy); riêng `04-qa` là symlink → exit 2 ("thiếu 04-qa/, hoặc 04-qa là symlink — không theo"), không `stat` vào đích. Bằng chứng trích là symlink hoặc trỏ vào thư mục cấm → tính là **thiếu**. Mọi mục bị bỏ (symlink, tên giống bí mật, thư mục cấm do đường dẫn trích) được liệt kê kèm lý do trong mục "Bỏ qua" của đầu ra.
- Kiểm chứng (AIC-004 vòng 2): audit hook Python kiểm theo **`realpath`** của mọi sự kiện `open`/`os.listdir`/`os.scandir` (không chỉ theo tên đường dẫn — symlink `reviews/x.md -> ../../.secrets/…` có tên vô hại) và bọc `os.stat`/`os.lstat` (`stat` xét `realpath`, `lstat` xét chính đường dẫn): trên `projects/vending-machine` và fixture — 0 lần mở ghi, 0 lần mở/liệt kê/`stat` vào `.secrets/`/`node_modules/`, 0 lần mở qua symlink, 0 sự kiện mạng/tiến trình con/xóa/đổi tên; danh sách file + mtime của dự án trước/sau trùng nhau. Đối chứng: bản vòng 1 chạy trên fixture mới bị cùng hook bắt 1 lần mở `.secrets/README.md` qua `reviews/zz-link.md`. AIC-005 (m-7): hook bổ sung bọc `DirEntry.is_dir/is_file/stat` để bắt `stat` ngầm theo symlink — bản AIC-004 có 1 lần (`os.walk` gọi `is_dir()` trên `automation/shared`) và 1 `stat` vào `.secrets/qa2` khi `04-qa` là symlink; bản AIC-005: 0 và 0, đầu ra fixture/`vending-machine` trùng từng byte với bản AIC-004.

## Quy tắc đếm (cố định — không diễn giải tự do)
**TC và trạng thái**: mỗi `04-qa/test-cases/TC-*.md` là một TC, ID lấy từ tên file. Trạng thái lấy từ dòng `- **Trạng thái review**: …`: bắt đầu bằng `Approved (lead)` → *Approved (lead)*; bắt đầu bằng `Approved` (khác) → *Approved* (đã qua qa-manager, được thực thi); `Changes Requested`; `In Review`; `Draft`. ID TC trong văn bản nhận cả dạng có/không tiền tố `TC-` (`TC-SOUT-007`, `SOUT-007`), dạng gộp `SOUT-007/014`, và chỉ tính nếu file TC tồn tại.

**M1 — Tỉ lệ TC bị trả review** = |tập Changes Requested| / |tập được review|.
- Tập Changes Requested: TC có trạng thái `Changes Requested` ∪ TC ở **ô đầu** của một dòng bảng trong `04-qa/reviews/*.md` mà các ô còn lại chứa "Changes Requested".
- Tập được review (mẫu số chung M1, M2): TC có trạng thái Approved / Approved (lead) / Changes Requested ∪ tập Changes Requested ∪ tập M2.

**M2 — Tỉ lệ TC bị reviewer sửa trực tiếp** = |tập đã sửa| / |tập được review|. Tập đã sửa: TC ở ô đầu của một dòng bảng trong file review mà các ô còn lại chứa "đã sửa" / "đã thêm" / "đã bổ sung" / "đã cập nhật" / "đã viết lại" (không phân biệt hoa thường).

**M3 — Vi phạm cổng tự kiểm phát hiện sau `In Review`**: chỉ có nghĩa khi `_traceability.md` có mục `## Tự kiểm` (cổng của AIC-001); nếu không → `N/A`. Đếm các dòng thuộc bảng có cột `Vấn đề` và cột `Mức…` trong file review, với Mức bắt đầu bằng `Must` hoặc `Should`; mỗi dòng gán cho tiêu chí đầu tiên (1→5) có từ khóa xuất hiện trong ô `Vấn đề`:

| Tiêu chí | Từ khóa (không phân biệt hoa thường) |
|---|---|
| 1 ID | trùng id, id tc, id không khớp, tên file |
| 2 Bước ↔ kết quả | kết quả mong đợi, 1-1, kiểm chứng, hoạt động bình thường |
| 3 Dữ liệu/escape | escape, unicode, ký tự, dữ liệu cụ thể, dữ liệu mơ hồ, dữ liệu test, file dữ liệu |
| 4 Độ phủ trường | độ phủ, chưa phủ, thiếu tc, tc positive, tc negative, boundary, giá trị biên |
| 5 Metadata/truy vết | metadata, automatable, loại automation, tags, mức rủi ro, story/ac, truy vết, _traceability, ứng viên automation |

M3 = số dòng khớp. Chi tiết in cả dòng khớp (`→TK<n>`) lẫn dòng Must/Should **không** khớp từ khóa (`→TK?`) để `ai-qa` rà tay. Kèm "độ chính xác tự kiểm" = số tiêu chí mục `## Tự kiểm` tự báo `Đạt` (dòng bắt đầu bằng số 1–5 có "Đạt", không có "Không đạt") mà có ≥ 1 dòng nhận xét gán cùng tiêu chí. Khi M3 = `N/A`, công cụ vẫn in số dòng khớp từ khóa làm giá trị tham chiếu (cùng quy tắc, để so sánh sau pilot).

**M4 — Flaky rate** (cần `04-qa/automation/`; không có → `N/A`) = |TC ở dòng bảng `Chi tiết` của `04-qa/execution/run-*.md` có chữ "Flaky"| / |TC có Kết quả `Pass`/`Fail`/`Skipped` trong các run đó| (`Blocked` không tính là đã chạy), **chỉ tính TC có ID trong tên test** (`test('TC-…'`, kể cả `test.skip`/`test.fixme`/`test.only`/`test.fail`/`test.slow`) của file `*.spec.*`/`*.test.*` trong `04-qa/automation/` — dòng run thủ công của `qa-manual-tester` (cũng ghi vào `run-*.md`) không vào mẫu số; danh sách TC bị loại in ở chi tiết. Kèm số dòng có annotation `quarantine` trong `04-qa/automation/` (bỏ `node_modules/`).

**M5 — Thay đổi assertion không có căn cứ**: `N/A` cho tới khi có báo cáo `qa_guard.py assertions` (AIC-005).

**M6 — Bug lọt (proxy)** = |phát hiện không trỏ tới TC Approved| / |tổng phát hiện|.
- Phát hiện = (a) mỗi file `04-qa/bugs/BUG-*.md` (TC lấy từ dòng `TC liên quan`); (b) mỗi dòng của bảng có cột `Kết quả` trong `04-qa/execution/*.md` mà ô Kết quả khớp `fail`, `bug`, `nghi bug`, `critical`, `high`, `medium`, `low`, `cao`, `trung bình`, `thấp`, `TB`, hoặc ô `Bug` (nếu có) khác rỗng/`—`. Dòng có ô `Bug` trỏ tới file `BUG-*.md` đã có thì chỉ đếm qua file BUG (không đếm trùng). Bảng không có cột `Kết quả` (ví dụ bảng "Phát hiện" B-xx của báo cáo đánh giá, bảng O-xx của báo cáo tạm) **không** được đếm.
- "Trỏ tới TC Approved": ô đầu của dòng (hoặc `TC liên quan` của BUG) có ID TC với trạng thái *Approved* (không tính *Approved (lead)*).
- **M6b — bug sau release**: `N/A` khi chưa có `05-release/`; khi đã có Go/No-Go → đếm thủ công bug do chủ văn phòng/người dùng báo sau Go, ghi trong báo cáo.

**M7 — Tuân thủ cấu trúc đầu ra** = số kiểm đạt / số kiểm áp dụng, 3 kiểm:
1. Có `04-qa/execution/run-YYYY-MM-DD*.md` và mỗi file có `## Tổng kết`, `## Chi tiết`, bảng có cột `Kết quả` + `Bug` (theo `office/templates/execution-run.md`). Không có run nhưng có file thực thi khác → `Không`; không có thực thi → `N/A`.
2. Có phát hiện (M6) → phải có `04-qa/bugs/BUG-*.md` và mỗi file có `Mức độ`, `TC liên quan`, `Trạng thái` (theo `bug-report.md`). Không có phát hiện → `N/A`.
3. Mọi đường dẫn bằng chứng trong backtick (đuôi png/jpg/jpeg/zip/txt/log/json/webm/html/md) trong `run-*.md` tồn tại (tương đối với thư mục run, gốc dự án hoặc `04-qa/`). Không có run → `N/A`.

## Giới hạn
- Công cụ dựa vào định dạng của template văn phòng (`tc-review.md`, `execution-run.md`, `bug-report.md`, `test-case.md`). File review/run viết khác chuẩn (không có bảng, ID TC trong đoạn văn, kết luận chỉ ở phần chữ) → công cụ đếm thiếu; `ai-qa` **đếm thủ công** phần đó, ghi rõ trong báo cáo (file, dòng, lý do) và tách riêng khỏi số do công cụ in.
- M1/M2 dùng trạng thái TC **hiện tại** (không có lịch sử); đo theo đợt thì chạy ngay sau mỗi đợt review và lưu kết quả.
- M3 dùng từ khóa nên có thể sót/nhầm; khi `ai-qa` điều chỉnh tay phải ghi dòng nào, lý do.
- Từ khóa mức độ ở M6 (`cao`, `thấp`…) có thể khớp dòng chỉ là ghi chú quan sát; đó là chủ ý (quan sát ngoài TC được tính là phát hiện ngoài TC).
- **M6 đếm theo dòng/file, không khử trùng**: một phát hiện ghi ở 2 dòng bị đếm 2 lần; phát hiện chỉ có trong bảng không có cột `Kết quả` (vd danh sách B-xx của báo cáo đánh giá) không được đếm; dòng có Kết quả `Pass…` nhưng ghi lỗi trong cột Ghi chú **không** được đếm. Vì vậy M6 nhạy với **cách ghi** (bảng kết quả ↔ `BUG-*.md` đã khử trùng): báo cáo so sánh phải nêu cả khoảng độ nhạy (xem `baseline.md` của pilot, đoạn "Độ nhạy M6"), không diễn giải M6 giảm do đổi định dạng ghi thành "ít bug lọt hơn".
- `--since` chỉ nhận ID TC ghi rõ trong file review (đủ dạng ở mục "TC và trạng thái"); **không** mở rộng dải kiểu `TC-X-001..010` → mẫu số có thể nhỏ hơn số TC thực được review (vd `vending-machine` với `--since 2026-12-06`: 57 TC so với 70 khi không lọc). Khi dùng cho báo cáo, `ai-qa` đối chiếu tay và ghi chênh lệch.
- Kiểm `check_path` rồi mới mở (không khóa thư mục) — symlink bị tạo xen giữa hai bước ở thư mục cha không được chặn tuyệt đối; thành phần cuối được `O_NOFOLLOW` chặn. Chấp nhận được vì công cụ chạy trên thư mục dự án tĩnh, không có tiến trình khác ghi đồng thời.
- Không đo M8; không thay review của con người/agent.

## Kiểm thử
Fixture `fixtures/sample-project/` (dự án giả 6 TC, có `.secrets/`, file tên giống credentials, `node_modules/` giả, **3 symlink** trỏ vào `.secrets/`: file review `04-qa/reviews/zz-link.md`, file bằng chứng `04-qa/execution/evidence/2026-01-12/link-004.txt`, thư mục `04-qa/automation/shared`; một dòng run chạy tay không có test spec; file review thứ hai có ngày cho `--since`) với đáp án viết trước `fixtures/sample-project.expected.md`:
```
python3 -I tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project
python3 -I tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project --since 2026-02-01
```
Kết quả phải khớp đáp án 100% (mặc định: M1 40.0% 2/5, M2 40.0% 2/5, M3 4, M4 33.3% 1/3, M6 66.7% 2/3, M7 2/3 đạt với bằng chứng 4 trích / 2 thiếu, mục "Bỏ qua" đúng 4 mục; `--since 2026-02-01`: M1 50.0% 1/2, M2 0.0% 0/2, M3 0). Nếu công cụ theo symlink, M1 thành 60.0% 3/5. Biến thể `fixtures/symlink-04qa/` (`04-qa` là symlink tới `.secrets/qa2`, AIC-005): `python3 -I tools/qa-metrics/collect.py tools/qa-metrics/fixtures/symlink-04qa` → exit 2, không đọc/`stat` gì trong `.secrets/`. Sao chép fixture phải giữ symlink (`cp -a`/`cp -R -P`); mất symlink thì tạo lại bằng lệnh cuối file đáp án. Sửa công cụ → chạy lại fixture và vending-machine, so với `baseline.md`.

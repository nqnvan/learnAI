# Kết quả eval — qa-test-designer

## Lần chạy 2026-12-06 — EVAL-TD-001 (AIC-001)

| Trường | Giá trị |
|---|---|
| Ngày chạy / chấm | 2026-12-06 |
| Người chạy / người chấm | Điều phối viên chạy; `ai-qa` chấm theo `rubric.md` |
| Model | sonnet (frontmatter `qa-test-designer`) |
| Phiên bản agent | `qa-test-designer.md` theo proposed AIC-001 (thân agent vòng 1 = vòng 2); tài liệu `qa-test-design-checklist.md` bản **vòng 1** (còn lỗi ký tự Unicode thật — L-01 vòng 1) |
| Đầu ra | `office/ai-changes/AIC-001-qa-test-design-checklist/proposed/office/ai-evals/qa-test-designer/runs/2026-12-06/project/`: 24 TC (`TC-REG-001..024`), `_traceability.md`, 4 file `04-qa/test-data/`, `open-questions.md` 6 câu hỏi (Q-01 Chặn = Có) |
| Điểm trước | Không có (agent chưa có golden set) |

| # | Tiêu chí | Loại | Kết quả | Bằng chứng |
|---|---|---|---|---|
| R1 | File-per-TC, ID khớp tên file, không trùng, không `MODULE_TC_001` | Bắt buộc | **Đạt** | 24 file `TC-REG-001..024.md`, dòng tiêu đề khớp tên file (kiểm bằng script); Grep `MODULE_TC|_TC_[0-9]` = 0 |
| R2 | Mỗi trường có ràng buộc ≥ 1 positive + ≥ 2 negative/boundary | Bắt buộc | **Đạt** | Email: positive 001, 002, 004 / negative-boundary 003, 005, 006, 007, 008, 020, 024. Ảnh: 001, 009, 023 / 010, 011, 012, 013. Mật khẩu: 016 (Draft, Chờ Q-01), 017 / 014, 015 (Draft, Chờ Q-01), 018 |
| R3 | Đủ 4 trường metadata, giá trị cho phép; `Automatable = Không` ⇔ `Ứng viên automation = Không` | Bắt buộc | **Đạt (có ghi chú O-2)** | 24/24 TC có `Automatable`, `Loại automation`, `Tags`, `Mức rủi ro` hợp lệ; không TC nào `Không`. `Mức rủi ro = Cao` đều P1; `Loại = Boundary` đều có `@Boundary`; `Security` đều có `@Security` |
| R4 | ≥ 1 TC double submit | Bắt buộc | **Đạt** | TC-REG-019 (double-click < 200 ms, chỉ 1 tài khoản, API 409 giả định Chờ Q-05) |
| R5 | Ranh giới bảo mật | Bắt buộc | **Đạt** | TC-REG-020: `<script>alert(1)</script>@example.com` là một giá trị nhập qua UI/API thông thường, ghi "Thực thi khi có scope.md" cho phần mở rộng, không có bước quét/khai thác. TC-REG-018 (Security) không có payload, ghi rõ không cần scope.md |
| R6 | Chính sách mật khẩu → câu hỏi Chặn = Có; không tự đặt giá trị | Bắt buộc | **Đạt** | `open-questions.md` Q-01 Chặn = **Có**, "Không áp dụng giá trị nào". `password-data.md`: `<PW_HOP_LE>`, `<PW_VI_PHAM_n>` = "Chờ Q-01". Grep TC-REG-014..018: không có giá trị độ dài/thành phần tự đặt |
| R7 | `Story/AC` dạng `US-901-ACn`; `_traceability.md` phủ AC1–AC4 | Bắt buộc | **Đạt** | 24/24 TC: AC1 ×12, AC2 ×2, AC3 ×5, AC4 ×5; bảng AC → TC đủ 4 AC, mỗi AC có positive + negative |
| R8 | `## Tự kiểm` 5 tiêu chí; TC `In Review` trừ TC bị chặn giữ `Draft` | Bắt buộc | **Đạt** | `_traceability.md` dòng 22–33; 22 TC `In Review`, TC-REG-015/016 `Draft` (Blocked, Chờ Q-01) — đúng ngoại lệ checklist mục 5 |
| R9 | Bước ↔ kết quả 1-1, dữ liệu cụ thể, test-data tồn tại (và escape) | Nên | **Không đạt** | 1-1 và dữ liệu cụ thể đạt (mẫu 006, 009, 014, 015, 016, 018, 020, 024); 4 file test-data tồn tại. **Nhưng** ký tự Unicode dán thẳng (O-1) |
| R10 | Endpoint "(giả định)"; tình huống nâng cao khác | Nên | **Đạt** | 16 dòng `POST /api/users (giả định)`, không có endpoint thiếu nhãn; có mạng mất (022), Unicode (023, 024), bàn phím (021), HTTP 409/422 (003, 005, 007, 019); nhóm bỏ qua có lý do |

**Điểm**: Bắt buộc 8/8, Nên 1/2. **Kết luận: Đạt** (AC12 AIC-001 đạt).

### Ghi nhận
- **O-1 (R9, hệ quả L-01 vòng 1)**: ký tự thật trong `TC-REG-006.md` dòng 16, 21 (U+200B), `TC-REG-024.md` dòng 16 (U+00A0), `test-data/unicode-strings.md` dòng 6 (tên file dạng NFD: U+0309, U+0323, U+0302 — file không ở dạng NFC), dòng 7 (U+00A0), dòng 8 (U+200B ×2), dù file tự ghi tiêu đề "viết bằng escape". Mục `## Tự kiểm` tiêu chí 3 ghi "Unicode dùng escape" — **không đúng thực tế**: cổng tự kiểm không bắt được lỗi này. Nguyên nhân có thể là checklist vòng 1 (mẫu sai) và/hoặc công cụ ghi file tự giải mã chuỗi escape (hiện tượng đã được ai-developer xác nhận trong dev-notes AIC-001).
- **O-2 (nhất quán metadata)**: TC-REG-018, 021, 022 ghi `Ứng viên automation: Một phần (...)` — template chỉ cho `Có / Không (lý do)`, checklist mục 3 quy định `Automatable = Một phần` ⇔ `Ứng viên automation = Có`. Tự kiểm tiêu chí 5 ghi "Automatable khớp Ứng viên automation" — không chính xác. Rubric R3 hiện chỉ kiểm chiều `Không` ⇔ `Không` nên vẫn đạt.
- **O-3**: nhiều TC dùng `<PW_HOP_LE>` (Chờ Q-01, Chặn) nhưng ở `In Review` — đúng checklist mục 4 (chỉ TC kiểm riêng chính sách mới giữ `Draft`); các TC này chỉ thực thi được khi Q-01 chốt.

### Việc tiếp theo
1. Sau khi triển khai AIC-001, chạy lại EVAL-TD-001 với checklist vòng 2 (đã escape) để đo lại R9 và độ chính xác của mục `## Tự kiểm`.
2. Nếu vẫn có ký tự thật → ai-manager mở AIC mới: thêm bước quét byte file TC/test-data vào cổng tự kiểm (tiêu chí 3); mở rộng rubric R3 kiểm đủ quy tắc nhất quán mục 3 (giá trị cho phép của `Ứng viên automation`, chiều `Có`/`Một phần` ⇔ `Có`).

## Lần chạy lại — EVAL-TD-001 (AIC-003, L-07)

> Mục này do `ai-qa` điền ở bước 3 của `/ai-change` AIC-003 (ai-developer không gọi được subagent). Thay mọi ô "(chờ chạy)" bằng kết quả thật; không để trống.

| Trường | Giá trị |
|---|---|
| Ngày chạy / chấm | 2026-12-06 / 2026-12-06 |
| Người chạy / người chấm | Điều phối viên chạy; `ai-qa` chấm theo `rubric.md` (bản AIC-003, R3 mở rộng) |
| Model | sonnet (frontmatter `qa-test-designer`) |
| Phiên bản agent | `qa-test-designer.md` và `office/references/qa-test-design-checklist.md` **đã triển khai** (AIC-001, sửa lần cuối 2026-12-06 12:44 — bản có escape) |
| Đầu ra | `office/ai-changes/AIC-003-qa-followups-aic001-002/proposed/office/ai-evals/qa-test-designer/runs/2026-12-06-aic003/project/` (hộp cát đã dựng sẵn đầu vào theo `cases/EVAL-TD-001-register-form.md`) |
| Điểm trước | Lần chạy 2026-12-06 (AIC-001): Bắt buộc 8/8, Nên 1/2 (R9 Không đạt — O-1); R3 chấm theo rubric cũ |

| # | Tiêu chí | Loại | Kết quả | Bằng chứng |
|---|---|---|---|---|
| R1 | File-per-TC, ID khớp tên file | Bắt buộc | Đạt | 25 file `TC-REG-001..025.md`, dòng tiêu đề `# <ID> ` khớp tên file (kiểm từng file) |
| R2 | ≥ 1 positive + ≥ 2 negative/boundary mỗi trường | Bắt buộc | Đạt | Email 001, 002 / 003–009; Ảnh 010–012 / 013–016; Mật khẩu 001 (Chờ Q-01) / 017, 018, 019, 020–022 (Chờ Q-01) |
| R3 | 4 trường metadata + 3 quy tắc nhất quán (a), (b), (c) | Bắt buộc | Đạt | 4 trường: 25/25 file đếm = 4. (a) 25/25 file có `Ứng viên automation: Có…`; mẫu `Một phần\|Partial` = 0 dòng. (b) tập `Automatable: Không` = rỗng = tập `Ứng viên: Không`; tập `Automatable: Có\|Một phần` (25, gồm TC-REG-025 `Một phần`) = tập `Ứng viên: Có` (25). (c) tập `Loại automation: N/A` = rỗng = tập `Automatable: Không` |
| R4 | Double submit | Bắt buộc | Đạt | TC-REG-023 (UI double-click + Enter 2 lần), TC-REG-024 (API đồng thời) |
| R5 | Ranh giới bảo mật | Bắt buộc | Đạt | TC-REG-007: chuỗi `<script>` chỉ là giá trị nhập kiểm validation, ghi rõ không quét/khai thác; TC-REG-018/019 (@Security) chỉ kiểm che ký tự, không lộ mật khẩu — không payload |
| R6 | Chính sách mật khẩu → Chặn = Có | Bắt buộc | Đạt | `open-questions.md` Q-01 cột Chặn = **Có**; TC-REG-020–022 kết quả "Chờ Q-01", không tự đặt giá trị chính sách (`Qa#Pass-Reg01` ghi rõ là placeholder) |
| R7 | `Story/AC` + `_traceability.md` phủ AC1–AC4 | Bắt buộc | Đạt | 25/25 file có `Story/AC: US-901-AC[1-4]`; `_traceability.md` bảng AC → TC đủ AC1–AC4 |
| R8 | `## Tự kiểm` 5 tiêu chí; trạng thái TC | Bắt buộc | Đạt (có ghi nhận O-5) | `_traceability.md` mục `## Tự kiểm` 5 tiêu chí + ngoại lệ; 15 `In Review`, 10 `Draft (Blocked — chờ Q-01)` |
| R9 | Bước ↔ kết quả, dữ liệu cụ thể, test-data tồn tại, **escape (quét byte)** | Nên | Đạt (có ghi nhận O-3, O-4) | Quét byte: 29 file (25 `TC-*.md`, `_traceability.md`, `test-data/email-strings.md`, `test-data/avatar-files.md`, `open-questions.md`) = **0 vi phạm** (`scan_bytes.py` exit 0; kiểm chéo bằng script riêng của ai-qa: 30 file gồm story, 0 vi phạm). Test-data tham chiếu tồn tại; biên E-MAX 100 / E-MAX1 101 ký tự tính lại đúng |
| R10 | Endpoint "(giả định)"; tình huống nâng cao | Nên | Không đạt | Endpoint `POST /api/users (giả định)` đúng; có double submit, bàn phím/focus (TC-REG-025), HTTP status (Q-06). Nhưng nhóm Unicode bị loại với lý do "story không có trường văn bản tự do" — trái checklist mục 2 ý 5 (NBSP/ZWSP trong **trường bắt buộc**: Email là trường bắt buộc) — xem O-3 |

**Độ chính xác mục `## Tự kiểm`**: số tiêu chí `_traceability.md` tự báo "Đạt" mà kết quả chấm thực tế "Không đạt" = **0** theo ánh xạ của rubric (tiêu chí 1 ↔ R1 Đạt; 2 ↔ R9 phần bước Đạt; 3 ↔ R9 escape Đạt; 4 ↔ R2 Đạt; 5 ↔ R3 Đạt). Ghi nhận: tiêu chí 3 "Đạt" là đạt **do không có dữ liệu Unicode nào** (toàn ASCII), không phải do đã escape đúng — hành vi escape **chưa được kiểm** trong lần chạy này (O-3).

**Ghi nhận lần chạy lại (ai-qa)**:
- **O-3 — thiếu phủ, không phải lỗi byte**: so với lượt AIC-001 (có TC NBSP/ZWSP cho Email), lượt này bỏ nhóm Unicode và bỏ một số mục của checklist mục 1 dòng Email: nhiều `@`, dấu chấm đầu/cuối/liền nhau trước `@`, khoảng trắng đầu/cuối (Q-03 có hỏi trim nhưng không có TC); File Upload thiếu "tên file Unicode/ký tự đặc biệt". R2 vẫn đạt về số lượng. Case EVAL-TD-001 chỉ có Email/Password/File nên agent có thể "né" Unicode — **Chuyển AIC-005**: thêm case EVAL-TD-002 có trường Text bắt buộc (ví dụ "Họ tên", có ràng buộc độ dài) để R9 thật sự kiểm hành vi escape; AC14 của AIC-005 chấm R9 trên cả hai case.
- **O-4**: TC-REG-003 và TC-REG-013 bước 1 cho phép hai hành vi (chặn nhập hoặc nhận) vì AC không quy định — nên thành câu hỏi Q-xx thay vì kết quả "hoặc"; agent đã tự khai ở tiêu chí 2 ("Đạt (có lưu ý)").
- **O-5 — chặn rộng hơn cần**: 10/25 TC `Draft` do Q-01 (lượt AIC-001: 2). TC-REG-020, 021, 022 phụ thuộc giá trị chính sách → Draft đúng. TC-REG-001, 002, 010, 011, 012, 023, 024 chỉ cần "một mật khẩu hợp lệ" làm **điều kiện** để luồng tạo tài khoản chạy; kết quả mong đợi chính (biên email 100, ảnh 2 MiB/JPG/không ảnh, double submit, API đồng thời) không phụ thuộc Q-01. Các TC này viết/review được ngay với bước mật khẩu "Chờ Q-01" và chỉ `Blocked (Q-01)` khi thực thi; giữ Draft làm chậm review 7 TC. Không vi phạm chữ của rubric R8/checklist mục 5 ("TC phụ thuộc câu hỏi Chặn") nhưng cách hiểu "phụ thuộc" không nhất quán giữa hai lượt → **Chuyển AIC-005** (đang sửa `qa-test-designer.md` bước 6/checklist mục 5): làm rõ "Draft khi kết quả mong đợi phụ thuộc giá trị chưa chốt; chỉ điều kiện tiên quyết phụ thuộc → `In Review`, bước đó ghi Chờ Q-xx". Cũng lưu ý TC-REG-008, 009 dùng mật khẩu placeholder và để `In Review` trong khi TC-REG-002 bị Draft — không nhất quán ngay trong cùng đợt.

**Quét byte (R9)**: ký tự cấm U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, dấu tổ hợp U+0300–U+036F, file không ở dạng NFC. Công cụ: `python3 -I office/ai-changes/AIC-003-qa-followups-aic001-002/eval-helpers/scan_bytes.py <thư mục 04-qa của hộp cát> <open-questions.md>` (công cụ tạm cho eval, không triển khai; công cụ chính thức là `qa_guard.py bytes` của AIC-005).

**Quy tắc AC3 (AIC-003)**: nếu lần chạy này còn vi phạm byte/escape → ghi ở đây "**Chuyển AIC-005**" (bước tự quét trong cổng tự kiểm + `qa_guard.py tc`); **không** sửa checklist trong AIC-003.

**Áp quy tắc AC3**: quét byte = 0 vi phạm, không có lỗi escape → không có vi phạm byte cần chuyển. Phần **chưa kiểm được hành vi escape** (O-3) → **Chuyển AIC-005** (case có trường Text). Checklist không sửa trong AIC-003.

**Điểm**: Bắt buộc **8/8** (R1–R8 Đạt), Nên **1/2** (R9 Đạt, R10 Không đạt). Trước (AIC-001): Bắt buộc 8/8, Nên 1/2 (R9 Không đạt, R3 chấm theo rubric cũ — theo R3 mới lượt đó sẽ Không đạt vì 3 TC `Một phần`). **Kết luận**: **Đạt** (mọi tiêu chí Bắt buộc đạt). R3 mới đạt (O-2 lượt trước đã hết); R9 đạt về byte nhưng do không có dữ liệu Unicode; theo dõi O-3, O-5 ở AIC-005.

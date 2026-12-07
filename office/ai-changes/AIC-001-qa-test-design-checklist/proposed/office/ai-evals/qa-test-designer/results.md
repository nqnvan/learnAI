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

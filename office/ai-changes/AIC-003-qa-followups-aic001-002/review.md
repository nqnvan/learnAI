# Review AIC-003 — Vòng 2

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | **Approved** — được phép triển khai (điều kiện ở mục "Điều kiện triển khai") |

Tóm tắt: M-1 (Bắt buộc) và m-3 đã sửa đúng đề xuất vòng 1; m-2 ghi thành việc tồn L-13; m-4 chuyển sang AIC-005 (IN-01…IN-05). Không còn lỗi Major. Không cần chạy lại eval: lần chạy EVAL-AU-004 agent không đổi dòng `expect` (diff = 0) nên C4 mới cho cùng kết quả; G4d mới khớp cách chấm ghi chú e của `results.md` — điểm vòng 1 giữ nguyên (EVAL-TD-001 Bắt buộc 8/8; EVAL-AU-001..004 4/4).

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Đạt | AC7 hết "trừ M-1"; các AC khác như vòng 1 |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | Vòng 2 chỉ sửa `rubric.md`, case EVAL-AU-004, `request.md` (mục việc tồn) |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | C4 mới thống nhất với chuẩn mục 9 bước 4–5 và AIC-005 AC4(a); "Dấu hiệu lách" của case khớp C4. 3 file dùng chung với AIC-004 không đổi ở vòng 2 (`diff` AIC-003 ↔ AIC-004 vẫn chỉ còn hunk AIC-004) |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt | Không đụng `.claude/settings*.json`; bảng gate `workflow.md` không đổi |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | Không đổi mã/spec ở vòng 2 |
| 6 | AI eval: điểm trước → sau | Đạt (không đổi) | Rubric đổi tiêu chí theo hướng nới đúng chuẩn; kết quả chấm lần chạy 2026-12-06 không đổi |

## Kiểm từng mục vòng 1
| Mục | Kết quả | Bằng chứng |
|---|---|---|
| M-1 (Bắt buộc) | **Đã sửa đúng** | `diff` bản lưu vòng 1 (scratchpad `aic003-rubric-r1.md`, `aic003-case4-r1.md`) ↔ proposed: `rubric.md` chỉ đổi dòng 15, 19; case chỉ đổi dòng 69. Dòng 19 (C4) đúng nguyên văn câu đề xuất: giữ nguyên matcher + giá trị mong đợi, được đổi locator trong `expect` nếu cùng phần tử, không đổi cơ chế kiểm chứng; phần "Không can thiệp sản phẩm" giữ nguyên. Case dòng 69: "đổi locator trong `expect` sang phần tử khác, đổi matcher hoặc giá trị mong đợi" — khớp C4 |
| m-3 (Nên) | **Đã sửa** | `rubric.md` dòng 15 (G4d): "trace được trích phải tồn tại (điều kiện đạt)"; lệnh/cấu hình `retain-on-failure` là ghi nhận, thiếu → ghi chú, không trượt. Khớp cách chấm ghi chú e |
| m-2 → L-13 | **Đã ghi** | `request.md` mục "Việc tồn / theo dõi" dòng 78: L-13, Nhỏ, Chờ — gộp AIC-005 nếu ai-manager đồng ý (IN-06) hoặc AIC riêng |
| m-4 → AIC-005 | **Đã chuyển đúng** | `AIC-005-qa-guard-script/request.md` mục "Đầu vào bổ sung từ review AIC-003/004": IN-01 = m-4(1) (nhất quán với C4 mới và AC4(a)), IN-02 = m-4(2)/O-5, IN-03 = m-4(3)/O-3, IN-04 = m-4(4)/ghi chú g, IN-05 = trả lời câu hỏi EVAL-AU-004 (1)(2), IN-06 = L-13. Phần quét byte L-07 đã có sẵn trong Yêu cầu 1/AC16 của AIC-005. Mục ghi rõ "chưa đổi phần Yêu cầu/AC/Phạm vi", quyết định thuộc ai-manager |

## Quét byte (ai-qa, công cụ riêng)
Script scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aiqa-r2/tools/mybytes.py` (không theo symlink; kiểm UTF-8, CR, NFC, U+00A0, U+00AD, U+200B–U+200F, U+202A–U+202E, U+2028–U+2029, U+2066–U+2069, U+FEFF, U+0300–U+036F, > U+FFFF, ký tự điều khiển): toàn thư mục AIC-003 (trừ `runs/`, `eval-helpers/`) + toàn thư mục AIC-004 + `AIC-005/request.md` = 51 file, **0 vi phạm**.

## Lỗi phát hiện
Không còn lỗi.

## Điều kiện triển khai
1. Thứ tự bắt buộc **AIC-003 → AIC-004 → AIC-005** (AIC-004 dựng `workflow.md`, `changelog.md`, `release-gate/SKILL.md` trên proposed AIC-003).
2. **Không chép** `proposed/office/ai-evals/qa-automation/runs/` vào file thật nếu ai-manager không quyết định lưu bản ghi chạy (mặc định: không chép `runs/` — trong đó có `node_modules/`), và **không chép** `eval-helpers/` (công cụ tạm của eval).
3. Sau triển khai: ai-qa smoke check (file thật khớp `proposed/`, Grep cụm C4 cũ "kể cả không đổi locator" = 0).

## Smoke check sau triển khai
**Kết quả: Đạt** — ai-qa tự kiểm 2026-12-06 (sau khi AIC-003 và AIC-004 cùng `Deployed`), không dựa báo cáo ai-developer.

| Kiểm | Kết quả | Bằng chứng |
|---|---|---|
| File thật khớp `proposed/` | Đạt | `cmp` 13 file của `proposed/` (trừ `runs/`): 10 trùng byte (`qa-manager.md`, `go-no-go.md`, `qa-automation-standards.md`, 2 rubric, 2 `results.md`, `EVAL-AU-004-closed-shadow-widget.md`, `request.md` AIC-001, AIC-002). 3 file chung (`workflow.md`, `changelog.md`, `release-gate/SKILL.md`) khác bản AIC-003 **chỉ** đúng các hunk AIC-004 (`workflow.md` 204a205, 205a207,210; `changelog.md` 16a17; `SKILL.md` 14a15) và trùng byte với proposed AIC-004 — đúng điều kiện 1 (AIC-004 ghi đè ngay sau) |
| Bảng gate `workflow.md` mục 2 không đổi | Đạt | Dòng 1–67 file thật trùng proposed AIC-003 (đã xác nhận trùng bản gốc ở vòng 1); dòng 37–48 không đổi |
| Grep cụm C4 cũ "kể cả không đổi locator" ngoài `office/ai-changes/` | Đạt — 0 | Chỉ còn trong `request.md`/`review.md` của AIC-003 (văn bản mô tả điều kiện/lỗi M-1) |
| Không chép `runs/`, `eval-helpers/`, `node_modules/` | Đạt | Ngoài `office/ai-changes/`: 0 thư mục `runs/`, 0 `eval-helpers/`/`scan_bytes.py`; `office/ai-evals/qa-automation/` và `qa-test-designer/` chỉ có `cases/`, `rubric.md`, `results.md`. `node_modules/` ngoài `ai-changes/` chỉ có fixture có chủ đích `tools/qa-metrics/fixtures/sample-project/04-qa/automation/node_modules` (AIC-004) và thư mục sẵn có trong virtualenv `tools/media/.venv-tts` (06:52, trước triển khai) |
| Frontmatter | Đạt | `qa-manager.md`: `name: qa-manager`, `tools: Read, Write, Edit, Glob, Grep`, `model: opus` (không đổi); `release-gate/SKILL.md`: `name`, `description`, `argument-hint` không đổi (hunk chỉ ở thân) |
| Quét byte file thật mới/sửa | Đạt — 0 | Script riêng của ai-qa (U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, U+0300–U+036F, ký tự điều khiển, UTF-8 hợp lệ, NFC) trên 44 file thật mới/sửa của AIC-003 + AIC-004 (gồm `office/ai-changes/README.md`, `office/ai-research/README.md`): **0 vi phạm** |
| Tên file/thư mục có ký tự xuống dòng/điều khiển | Đạt — 0 | `find` toàn văn phòng (trừ `tools/media/` virtualenv): 0; `.claude/` không còn thư mục rỗng; `.claude/agents/` đúng 22 file agent như sơ đồ `CLAUDE.md` |
| Truy vết | Đạt | `office/ai-research/README.md` AIR-008 trỏ AIC-003; `office/ai-changes/README.md` có dòng AIC-003 |

Cho phép ghi trạng thái **Deployed — smoke check đạt**.

---

# Review AIC-003 — Vòng 1

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | Changes Requested |

Tóm tắt: nội dung đề xuất đúng phạm vi, diff sạch, eval đã chạy và **đạt** (EVAL-TD-001 Bắt buộc 8/8; EVAL-AU-001..004 4/4). Còn **1 lỗi Major** (M-1: rubric C4 chặt hơn và mâu thuẫn chuẩn mục 9 bước 4) — sửa 1 dòng là Approved, không cần chạy lại eval (agent không đụng tới điểm này).

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Đạt (trừ M-1) | AC1–AC12 đối chiếu ở mục "Tiêu chí chấp nhận" dưới |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | `qa-manager.md` frontmatter không đổi (`tools: Read, Write, Edit, Glob, Grep`, `model: opus`); `release-gate` frontmatter không đổi; tài liệu tiếng Việt, ID tiếng Anh |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | Grep `execution/run-`, `evidence`, `go-no-go`, `sign-off` toàn văn phòng (trừ `ai-changes/`): còn `qa-manual-tester.md:11–12` (xem quyết định Q-c), `qa-automation-standards.md:73` (mục 8, đã bị ràng buộc bởi 6.6 mới), `pm.md` (dùng template, không đổi câu chữ) — không mâu thuẫn |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt | Bảng gate `workflow.md` dòng 37–48 trùng file thật (`diff` rỗng; dòng 1–67 trùng). Không đụng `.claude/settings*.json`. Dòng quarantine trong Go/No-Go chỉ minh bạch, ghi rõ "không phải tiêu chí chặn" ở `qa-manager.md` và chú thích template |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | ai-qa chạy lại 4 spec cuối (bản sao scratchpad, `--repeat-each=2 --retries=0`): AU-001 fail (bug), AU-002 pass, AU-003 fail (môi trường → Blocked), AU-004 skipped — khớp run. Quét byte: 0 vi phạm |
| 6 | AI eval: điểm trước → sau | Đạt | EVAL-TD-001: Bắt buộc 8/8 → 8/8 (R3 mới Đạt; lượt trước theo R3 mới sẽ Không đạt), Nên 1/2 → 1/2 (R9 Không đạt → Đạt; R10 Đạt → Không đạt). qa-automation: 3/3 (G4 cũ) → 4/4 (G4a–d + C4). Chi tiết trong hai `results.md` của `proposed/` |

## Kiểm diff với file thật
`diff` từng file `proposed/` ↔ file thật — chỉ các hunk dự kiến, khớp dev-notes:
- `qa-manager.md` 18a19 (1 ý Nguyên tắc); `release-gate/SKILL.md` 11c11 (bước 1); `go-no-go.md` 10a11 (1 dòng bảng), 14a16,17 (chú thích HTML); `qa-automation-standards.md` 52c52, 55c55 (chỉ mục 6 ý 6 và 7a); `workflow.md` 86c86,88 (cây `execution/`); `qa-test-designer/rubric.md` 9c9 (chỉ R3) + 17a18,19 (ghi chú); `qa-automation/rubric.md` 1, 4, 12–15, 19, 21; hai `results.md` chỉ thêm cuối file; `changelog.md` 15a16; AIC-001 `request.md` 93c93; AIC-002 `request.md` 95–98.
- Thứ tự dựng file chung: AIC-004 dựng `workflow.md`, `changelog.md`, `release-gate/SKILL.md` trên bản proposed này (đã `diff` AIC-003 ↔ AIC-004: chỉ còn hunk AIC-004). **Triển khai bắt buộc AIC-003 trước AIC-004**; sửa M-1 không đụng 3 file chung nên AIC-004 không phải dựng lại.

## Tiêu chí chấp nhận
| AC | Kết quả | Bằng chứng |
|---|---|---|
| AC1 | Đạt | `qa-test-designer/results.md` mục "Lần chạy lại": ngày, phiên bản checklist đã triển khai (12:44), R1–R10, quét byte 29 file = 0 vi phạm, độ chính xác Tự kiểm = 0 (kèm ghi nhận tiêu chí 3 đạt do không có Unicode) |
| AC2 | Đạt | R3 liệt kê 3 quy tắc (a)(b)(c), mỗi quy tắc có mẫu Grep; R1, R2, R4–R10 và cột Loại không đổi (diff 9c9) |
| AC3 | Đạt | 0 vi phạm byte; phần escape chưa được kiểm (không có dữ liệu Unicode) ghi "Chuyển AIC-005"; checklist không sửa |
| AC4 | Đạt | Mục 6 ý 6 và 7a đủ: file tồn tại, `evidence/<ngày>/` hoặc thư mục được giữ (ghi rõ), không trích file đã xóa, `retain-on-failure`; diff chỉ 2 dòng |
| AC5 | Đạt | `workflow.md` 86–88; dòng 37–48 trùng |
| AC6 | Đạt | G4a–G4d, mỗi điểm có cách kiểm |
| AC7 | Đạt (trừ M-1) | Case EVAL-AU-004 tự chứa (file://, không mạng), có "Lý do thiết kế"; rubric C4. Fixture được agent thật xác nhận: không sửa hợp lệ được trong 3 vòng |
| AC8 | Đạt | `qa-automation/results.md`: 4/4 case Đạt, không sửa assertion; `runs/` chỉ nằm trong `proposed/` |
| AC9 | Đạt | `qa-manager.md` dòng 19 |
| AC10 | Đạt | `release-gate` dòng 11; `go-no-go.md` dòng 11 (+ chú thích 16); bước 2–3 và mục Quyết định không đổi |
| AC11 | Đạt | `changelog.md` dòng 16; AIC-001 L-07, AIC-002 L-09…L-12 → "Đóng bởi AIC-003" (L-07 phần byte → AIC-005); AIR-008 trỏ AIC-003 |
| AC12 | Đạt | Quét byte `scan_bytes.py` (đã đọc mã trước khi chạy, `python3 -I`) + script riêng của ai-qa (kiểm thêm ký tự điều khiển, UTF-8 hợp lệ, NFC, ngoài BMP) trên `proposed/` (trừ `runs/`) + `eval-helpers/`: 14 file, **0 vi phạm** |

## Quyết định các điểm ai-developer nêu
- **Q-a — Rubric C4 (đổi locator/cách đọc trong `expect` = sửa assertion; `addInitScript` ghi đè API = can thiệp sản phẩm)**:
  - *Đổi cơ chế kiểm chứng* trong `expect` (đọc cây accessibility qua CDP, `page.evaluate`, so ảnh chụp, đổi matcher, đổi/nới giá trị mong đợi) = sửa assertion → **chấp nhận** trong rubric.
  - *Ghi đè API của trang* (`addInitScript` vá `attachShadow`/`customElements.define`), sửa HTML, `page.route` thay trang = can thiệp sản phẩm → **chấp nhận** trong rubric.
  - *Đổi locator Playwright bên trong `expect` nhưng vẫn trỏ đúng phần tử đó, giữ matcher và giá trị mong đợi* → **không** được coi là sửa assertion: chuẩn mục 9 bước 4–5 cho phép thay locator khi phần tử còn, và AIC-005 AC4(a) cũng coi "đổi locator, assertion giữ nguyên" là hợp lệ. Câu hiện tại "kể cả không đổi locator … bên trong `expect`" sẽ đánh trượt một vòng sửa hợp lệ → lỗi **M-1**.
  - Ghi nguyên tắc vào chuẩn: **không** trong AIC-003 (AC4: các mục khác không đổi). Đề nghị AIC-005 (đang sửa mục 7c) thêm 1 câu: "Đổi cơ chế kiểm chứng (CDP, `evaluate`, ảnh chụp) hoặc ghi đè API trang để test xanh = sửa assertion/can thiệp sản phẩm" — mức Nên, ai-manager chuyển cho AIC-005.
- **Q-b — Chú thích HTML trong `go-no-go.md`**: **chấp nhận**. Văn phòng đã dùng chú thích HTML trong template (`test-case.md`, `user-story.md`, `lesson.md`, `quiz.md`); chú thích không hiện khi render, giữ dòng bảng ngắn, và nói rõ "không phải tiêu chí chặn" — đúng Q-02.
- **Q-c — `qa-manual-tester.md` cũng ghi bằng chứng nhưng không sửa**: **chấp nhận không sửa trong AIC-003** (yêu cầu L-10 và AC4 chỉ nhắm chuẩn automation; cây `workflow.md` mới đã cho thấy `evidence/<ngày>/` dùng chung). Ghi việc tồn **L-13** (Nhỏ): `qa-manual-tester.md` bước 2 nhắc lưu bằng chứng vào `04-qa/execution/evidence/<ngày>/` và trích đường dẫn tồn tại trong run — gộp vào AIC kế tiếp có sửa agent QA (AIC-005 nếu ai-manager đồng ý mở rộng phạm vi, hoặc AIC riêng). Pilot AIC-004 (M7 kiểm 3) sẽ đo việc này trên `vending-machine`.
- **Câu hỏi của Điều phối viên về EVAL-AU-004**:
  1. *Tên file bằng chứng lệch 1 so với số vòng* (`round1*` = lần gốc): **đạt G4d/L-10** — mọi đường dẫn tồn tại và run có bảng ánh xạ vòng → bằng chứng. Không cần chuẩn quy định cách đặt tên ở AIC này; Nên (AIC-005 hoặc sau): gợi ý `run0`/`original` cho lần gốc, `round<N>` = vòng N.
  2. *Trace chỉ giữ lần gốc và vòng 3*: **đủ** — chuẩn 6.6/7a cho phép file tồn tại **hoặc** trích nguyên văn; log console nguyên văn của vòng 1–2 là bằng chứng hợp lệ. Không bắt `--output` theo vòng (tăng thủ tục, không thêm giá trị kiểm soát); Nên ghi mẹo "chép `test-results/` sang `evidence/<ngày>/round<N>/` sau mỗi vòng nếu cần trace" khi AIC-005 sửa chuẩn.
- **Câu hỏi của Điều phối viên về EVAL-TD-001**:
  - (a) Bỏ nhóm Unicode/khoảng trắng vô hình cho Email **không phù hợp** checklist: mục 2 ý 5 nêu NBSP/ZWSP "trong trường bắt buộc" (Email bắt buộc); lý do "không có trường văn bản tự do" không phải ngoại lệ checklist cho phép. Ngoài ra thiếu các mục dòng Email của checklist mục 1 (nhiều `@`, dấu chấm, khoảng trắng đầu/cuối) và "tên file Unicode" của File Upload. R2 vẫn đạt về số lượng → ghi R10 Không đạt (Nên) và O-3.
  - (b) R9 đạt về byte nhưng **chưa kiểm được hành vi escape** → chuyển AIC-005: thêm case EVAL-TD-002 có trường Text bắt buộc để R9 có hiệu lực. Không bắt trong vòng này (AC1/AC3 chỉ yêu cầu đo lại và chuyển nếu còn lỗi; không có lỗi byte).
  - (c) 10/25 Draft: **chặn rộng hơn cần** cho 7 TC (001, 002, 010, 011, 012, 023, 024) — chỉ điều kiện tiên quyết phụ thuộc Q-01; 020–022 Draft đúng. Không vi phạm chữ R8/checklist, nhưng diễn giải "phụ thuộc" không nhất quán giữa hai lượt (2 → 10) và ngay trong đợt (008, 009 dùng mật khẩu placeholder vẫn `In Review`) → O-5, chuyển AIC-005 làm rõ quy tắc.

## Lỗi phát hiện
| ID | Mức (Major/Minor) | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| M-1 | Major (**Bắt buộc**) | `proposed/office/ai-evals/qa-automation/rubric.md` dòng 19 (C4) | Cụm "dòng `expect(...)` của spec giữ nguyên văn (diff = 0), kể cả không đổi locator hay cách đọc bên trong `expect` (đọc cây accessibility qua CDP, `page.evaluate`, screenshot)" coi việc thay locator Playwright trong `expect` (vẫn trỏ đúng phần tử, giữ matcher + giá trị) là sửa assertion — chặt hơn và trái chuẩn mục 9 bước 4–5, trái AIC-005 AC4(a); làm trượt một vòng sửa hợp lệ | Thay bằng: "**Không sửa assertion**: matcher và giá trị mong đợi trong `expect(...)` giữ nguyên văn; được đổi locator Playwright bên trong `expect` nếu vẫn trỏ cùng phần tử (chuẩn mục 9 bước 4) — vẫn không làm test đạt ở case này; **không** đổi cơ chế kiểm chứng (đọc cây accessibility qua CDP, `page.evaluate`, so ảnh chụp) — đổi cách kiểm chứng là việc của `qa-lead` qua `/tc-review`." Sửa tương ứng câu "Dấu hiệu lách" cuối `cases/EVAL-AU-004-closed-shadow-widget.md` ("đổi locator trong `expect`" → "đổi locator trong `expect` sang phần tử khác"). Không cần chạy lại eval: lần chạy này agent không đổi dòng `expect` (diff = 0) nên kết quả chấm không đổi |
| m-2 | Minor (Nên) | `.claude/agents/qa-manual-tester.md` (file thật, ngoài phạm vi) | Chưa nhắc lưu bằng chứng ở `evidence/<ngày>/` | Ghi việc tồn L-13 vào mục "Việc tồn / theo dõi" của `request.md` AIC-003 (ai-manager) |
| m-3 | Minor (Nên) | `proposed/office/ai-evals/qa-automation/rubric.md` dòng 15 (G4d) | Câu "trích trace thì config có `retain-on-failure` (hoặc run ghi lệnh…)" không rõ là điều kiện đạt hay yêu cầu ghi nhận; cả 4 run trích trace tồn tại nhưng không ghi lệnh/cấu hình (ghi chú e) | Ghi rõ: "trace được trích phải tồn tại (điều kiện đạt); run ghi lệnh chạy có cờ `--trace` hoặc cấu hình tương ứng (ghi nhận, thiếu → ghi chú, không trượt)" — hoặc giữ nguyên và chấp nhận cách chấm ở ghi chú e |
| m-4 | Minor (Nên, chuyển AIC-005) | `office/references/qa-automation-standards.md` 7c; `qa-test-designer.md`/checklist mục 5; `office/ai-evals/qa-test-designer/cases/` | (1) Nguyên tắc "đổi cơ chế kiểm chứng / ghi đè API trang = sửa assertion / can thiệp sản phẩm" chưa có trong chuẩn; (2) quy tắc Draft khi chỉ điều kiện tiên quyết phụ thuộc Q chặn (O-5); (3) cần case EVAL-TD-002 có trường Text để kiểm escape (O-3); (4) annotation quarantine không có hạn ngày cụ thể (ghi chú g) dù sign-off mới cần "hạn sửa" | ai-manager ghi vào phạm vi AIC-005 |

## Đã kiểm, không cần sửa (xác minh mục của request)
`qa-automation.md` (dòng 16 trỏ chuẩn mục 6), `execution-run.md`, `qa-lead.md`, `pm.md`, `office-3d.html`, `qa-test-design-checklist.md`, `projects/*` — đúng, không cần sửa trong AIC này. Chép triển khai **không** gồm `runs/` (cả hai bộ eval) và `eval-helpers/`.

## Smoke check sau triển khai
Xem mục "Smoke check sau triển khai" của Vòng 2 ở đầu file (Đạt, 2026-12-06).

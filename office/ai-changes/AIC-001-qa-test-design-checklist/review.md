# Review AIC-001 — Vòng 2

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | **Approved** — được phép triển khai (điều kiện khi triển khai: L-06) |

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Đạt | AC2 nay đạt (L-01 đã sửa); AC12 đạt (EVAL-TD-001 R1–R8 đạt). AC1, AC3–AC11, AC13 giữ như vòng 1 |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | Frontmatter `qa-test-designer`, `qa-lead`, `ai-manager` không đổi so với file thật |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt | Diff proposed ↔ file thật (ai-qa tự chạy): `ai-manager.md` dòng 13, `qa-lead.md` dòng 11, `qa-test-designer.md` bước 2–7 + nguyên tắc, `tc-review/SKILL.md` dòng 15, 17, `CLAUDE.md` dòng 12 + quy tắc 9, 2 template, `workflow.md` dòng 169, 200–201, `changelog.md` dòng 14 — đúng dev-notes. `request.md` bảng ảnh hưởng đã có `ai-manager.md`, `THIRD-PARTY-NOTICES.md` (L-05) |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt | `tools` không đổi; bảng gate `workflow.md` mục 2 không đổi; không còn ký tự điều khiển hướng thật (L-01b) |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | Quét byte độc lập bằng script riêng của ai-qa (xử lý cả đường dẫn file lẫn thư mục): 30 file của hai thư mục AIC (trừ `runs/`, kể cả `request.md`, `dev-notes.md`) — vi phạm duy nhất là `review.md` dòng 44–45 của chính ai-qa (đã sửa ở vòng này, quét lại = 0). Lưu ý: `bytescan.py` của phiên chỉ duyệt thư mục (`os.walk`), truyền đường dẫn file sẽ báo "files scanned: 0" — không dùng để quét file lẻ |
| 6 | AI eval: điểm trước → sau | Đạt | EVAL-TD-001: trước — không có golden set; sau — Bắt buộc 8/8, Nên 1/2 (R9 không đạt, hệ quả L-01 vòng 1). Chi tiết `proposed/office/ai-evals/qa-test-designer/results.md` |

## Kiểm các mục vòng 1
| Mục | Kết quả | Bằng chứng |
|---|---|---|
| L-01 + L-01b | **Đã sửa** | Checklist dòng 20, 45–48 là escape ASCII (`\u00A0`, `\u200B`, `Nguy\u1EC5n` / `Nguye\u0302\u0303n`, `\u{1F468}\u200D...`, `\u0645...`, `\u202E`, `\u4E2D\u6587`). Quét toàn bộ `proposed/` cả hai AIC (trừ `runs/`): 0 ký tự U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, U+0300–U+036F, U+0600–U+06FF, ngoài BMP; mọi file ở dạng NFC |
| L-02 | **Đã sửa** | `THIRD-PARTY-NOTICES.md`: dự án, tác giả, repo, commit `8e33c0e`, bảng file chuyển thể, toàn văn MIT. Script so khớp: nội dung file `LICENSE` gốc (bỏ dòng trống đầu/cuối) nằm nguyên vẹn trong file = `True` (cả bản AIC-001 và AIC-002). Checklist dòng 3 giữ câu AC1 + trỏ file; changelog dòng 14 nhắc file mới |
| L-03 | **Đã sửa** | Checklist dòng 96 theo quy ước ID AC của dự án (mặc định `US-XXX-ACn`), dòng 5 đồng bộ |
| L-04 | **Đã sửa** | Checklist dòng 90: ngoại lệ TC Chặn = Có giữ `Draft`, vẫn tính độ phủ, ghi cột ngoại lệ. Eval xác nhận hiệu quả: TC-REG-015/016 `Draft`, 22 TC còn lại `In Review` |
| L-05 | **Đã sửa** | `request.md` dòng 45, 53, 55 |
| L-06 | Ghi nhận (điều kiện triển khai) | Chỉ chép `rubric.md`, `cases/`, `results.md` của `office/ai-evals/qa-test-designer/`; không chép `runs/` |
| Nhất quán file chung với AIC-002 | Đạt | Diff AIC-001 ↔ AIC-002 proposed: `THIRD-PARTY-NOTICES.md` chỉ bỏ dòng ghi chú điều kiện (dòng 22–23); `qa-lead.md` chỉ dòng 13; `workflow.md` chỉ đoạn bước 8 (sau dòng 53) và chú thích `references/`; `changelog.md` chỉ dòng AIC-002 |

## Eval
- EVAL-TD-001: **Đạt** — R1–R8 (Bắt buộc) 8/8; R9 Không đạt (Nên), R10 Đạt.
- R9: ký tự Unicode dán thẳng trong `TC-REG-006.md`, `TC-REG-024.md`, `test-data/unicode-strings.md` — hệ quả L-01 vòng 1 như đã dự báo; đáng chú ý là mục `## Tự kiểm` tự báo "Unicode dùng escape" (sai thực tế) và TC-REG-018/021/022 ghi `Ứng viên automation: Một phần` trái quy tắc nhất quán mục 3 nhưng tự kiểm ghi "khớp". Không chặn duyệt; theo dõi ở L-07.

## Lỗi phát hiện (vòng 2)
| ID | Mức (Major/Minor) | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| L-07 | Minor (theo dõi, không chặn) | `office/ai-evals/qa-test-designer/` (sau triển khai) | Cổng tự kiểm của agent báo "Đạt" ở tiêu chí 3 và 5 trong khi output có ký tự thật và `Ứng viên automation = Một phần` | Sau triển khai chạy lại EVAL-TD-001 với checklist vòng 2. Nếu còn lỗi → ai-manager mở AIC: thêm bước quét byte TC/test-data vào cổng tự kiểm tiêu chí 3; mở rộng rubric R3 kiểm đủ quy tắc mục 3 |

## Kết luận vòng 2
**Approved** — không còn lỗi Major. Được phép triển khai AIC-001 **trước** AIC-002, với điều kiện L-06 (không chép `runs/`). Sau triển khai ai-qa làm smoke check như mục dưới.

---

# Review AIC-001 — Vòng 1 (lưu lại; dòng 44–45 đã đổi sang escape ASCII ở vòng 2)

| Trường | Giá trị |
|---|---|
| Reviewer | ai-qa |
| Ngày | 2026-12-06 |
| Kết luận | **Changes Requested** (review tĩnh). Eval EVAL-TD-001: chờ kết quả eval |

## Checklist
| # | Tiêu chí | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | Đáp ứng mọi tiêu chí chấp nhận | Không đạt | AC2 không đạt (Unicode viết ký tự thật, không phải escape — L-01); AC12 chờ eval. Các AC còn lại đạt (bảng dưới) |
| 2 | Đúng chuẩn (frontmatter, tools tối thiểu, ngôn ngữ, template) | Đạt | Frontmatter `qa-test-designer`, `qa-lead`, `ai-manager` không đổi (`name`, `description`, `tools`, `model`). Tiếng Việt, ID/tên trường tiếng Anh. Template giữ nguyên trường/comment cũ |
| 3 | Đồng bộ file liên quan, không còn tham chiếu cũ (Grep) | Đạt (có ghi chú) | Diff proposed ↔ file thật: chỉ các hunk nêu trong dev-notes. Grep "Ứng viên automation", phạm vi Phòng AI, `office-3d.html`, SEC-101, `feature-flow`, `qa-manager`: khớp mục "Đã kiểm tra, không cần sửa". `ai-manager.md` sửa ngoài danh sách — giữ (xem quyết định 2) |
| 4 | An toàn: không nới quyền, không bỏ gate | Đạt (trừ L-01b) | `tools` không đổi; bảng gate `workflow.md` mục 2 không đổi (diff chỉ dòng 169, 200–201); review 2 vòng giữ; ranh giới XSS/SQLi + quy tắc 6 + chính sách xác thực Chặn = Có đúng AC5. Riêng ký tự điều khiển hướng U+202E thật trong tài liệu agent đọc là rủi ro (L-01b) |
| 5 | Chạy được (cú pháp/build/chạy thử) | Đạt | Tài liệu Markdown; quét byte phát hiện L-01. Không có mã/HTML cần build (`training/site` không bị ảnh hưởng) |
| 6 | AI eval (nếu đổi hành vi agent/prompt): điểm trước → sau | **Chờ kết quả eval** | EVAL-TD-001 (rubric R1–R10, R1–R8 bắt buộc) do Điều phối viên chạy; ai-qa chấm và chốt khi nhận kết quả |

### Đối chiếu tiêu chí chấp nhận
| AC | Kết quả | Bằng chứng |
|---|---|---|
| AC1 | Đạt | Checklist dòng 3 bắt đầu đúng nguyên văn, có link repo + commit `8e33c0e` (xem L-02 về toàn văn MIT) |
| AC2 | **Không đạt** | 15 loại, đánh số 1–15, không trùng, mỗi loại 5–8 điểm kiểm — đạt. Nhưng dữ liệu Unicode đặc biệt ở dòng 20, 45, 46, 47, 48 là **ký tự thật** (NBSP U+00A0, ZWSP U+200B, tổ hợp U+0302/U+0303, ZWJ U+200D, RLO U+202E, chữ Ả Rập), không phải escape `\uXXXX` (L-01). dev-notes ghi "đã viết escape" là sai thực tế |
| AC3 | Đạt | Mục 2: 7 nhóm; bảng 11 mã (200…500) có cột "Assert khi" |
| AC4 | Đạt | Mục 5: 5 tiêu chí theo `TC-<MODULE>-XXX`, `US-XXX-ACn`, `_traceability.md`; Grep `MODULE_TC`/`CRM_` = 0 |
| AC5 | Đạt | Mục 4 (+ nhắc ở dòng Password, OTP, mục 2.3) |
| AC6 | Đạt | 4 trường + giá trị cho phép; 7 dòng cũ và 3 comment cũ nguyên vị trí; comment tương thích ngược + quy tắc nhất quán (quyết định 4) |
| AC7 | Đạt | Bước 2 (a), bước 6 (b, ghi `## Tự kiểm` trong `_traceability.md`), bước 4 (c); `tools` không đổi |
| AC8 | Đạt | `qa-lead.md` dòng 11; dòng review delta, `tools` không đổi |
| AC9 | Đạt | `tc-review.md` 5 mục mới, 9 mục cũ giữ nguyên, vẫn 2 vòng |
| AC10 | Đạt | `tc-review/SKILL.md` dòng 15, 17; bước 1–4 và chế độ delta không đổi |
| AC11 | Đạt (kiểm lại sau triển khai) | `workflow.md` câu mục 3d + cây `references/`; `CLAUDE.md` dòng 12 + quy tắc 9 |
| AC12 | Chờ kết quả eval | Case EVAL-TD-001 + rubric phù hợp AC12 |
| AC13 | Đạt | Changelog proposed có dòng AIC-001; `office/ai-research/README.md` dòng 17–18 trỏ AIC-001 |

### Tương thích ngược
- 110 file trong `projects/vending-machine/04-qa/test-cases/` không có 4 trường mới → hợp lệ theo comment template và checklist mục 3. TC cũ có dòng `Thực thi` sau `Người viết` — không xung đột (trường mới cũng đặt sau `Người viết`).
- `_traceability.md` của vending-machine chưa có `## Tự kiểm` → chỉ bắt buộc cho đợt viết TC mới.
- Dự án dùng ID AC dạng `US-15 AC-15-01`, khác `US-XXX-ACn` mà cổng tự kiểm tiêu chí 5 yêu cầu (L-03).

## Lỗi phát hiện
| ID | Mức (Major/Minor) | File | Mô tả | Đề xuất sửa |
|---|---|---|---|---|
| L-01 | Major (Bắt buộc) | `proposed/office/references/qa-test-design-checklist.md` dòng 20, 45, 46, 47, 48 | Vi phạm AC2 và chính quy tắc của văn phòng (`qa-test-designer.md`, `tc-review/SKILL.md`): ký tự đặc biệt dán trực tiếp, không nhìn thấy/không phân biệt được (NBSP, ZWSP, NFC/NFD trông giống hệt nhau) → agent học sai mẫu | Viết lại bằng escape: dòng 20 và 48: NBSP `\u00A0`, zero-width `\u200B`; dòng 45: NFC `Nguy\u1EC5n`, NFD `Nguye\u0302\u0303n`; dòng 46: `\u{1F468}\u200D\u{1F469}\u200D\u{1F467}`; dòng 47: `\u0645\u0631\u062D\u0628\u0627`, RLO `\u202E` (CJK có thể giữ hoặc `\u4E2D\u6587`). Sau khi ghi file, **quét byte** (script liệt kê ký tự loại Zs/Cf/Mn/RTL ngoài ASCII) và dán kết quả vào dev-notes — công cụ ghi file có thể đã tự giải escape |
| L-01b | Major (Bắt buộc, gộp với L-01) | như trên, dòng 47 | U+202E (RIGHT-TO-LEFT OVERRIDE) thật trong tài liệu mà agent đọc có thể đảo chiều hiển thị phần còn lại của dòng (kiểu "Trojan Source") | Thay bằng `\u202E` như L-01 |
| L-02 | Major (Bắt buộc) | mới `proposed/office/references/THIRD-PARTY-NOTICES.md`; checklist dòng 3; `proposed/office/changelog.md` | Tài liệu dùng phần đáng kể cấu trúc/nội dung của bản gốc MIT (bảng 15 loại trường, cổng tự kiểm 5 tiêu chí, nhóm tình huống) → điều kiện MIT yêu cầu kèm thông báo bản quyền + toàn văn giấy phép | Tạo `office/references/THIRD-PARTY-NOTICES.md`: tên dự án, link repo, commit `8e33c0e`, danh sách file văn phòng chuyển thể (`qa-test-design-checklist.md`; AIC-002 thêm `qa-automation-standards.md`), **toàn văn MIT** với dòng `Copyright (c) 2026 Anh Tester` (chép từ file LICENSE gốc). Dòng 3 checklist giữ nguyên câu AC1, nối thêm "— toàn văn giấy phép: `office/references/THIRD-PARTY-NOTICES.md`". Changelog nhắc file mới |
| L-03 | Minor (Nên) | checklist dòng 95 (mục 5 tiêu chí 5) | "`Story/AC` dạng `US-XXX-ACn`" quá cứng với dự án đang dùng `US-15 AC-15-01` → TC mới viết trong vending-machine sẽ "Không đạt" tự kiểm | "`Story/AC` theo quy ước ID AC của dự án (mặc định `US-XXX-ACn`), truy vết được tới story" |
| L-04 | Minor (Nên) | checklist dòng 90/95 | Tiêu chí 4 và câu "có Không đạt → không chuyển In Review" có thể bế tắc khi trường bị chặn bởi câu hỏi Chặn = Có (Password): TC "Chờ Q-xx" giữ `Draft` | Thêm: "TC phụ thuộc câu hỏi Chặn (giữ `Draft`/Blocked, ghi 'Chờ Q-xx') vẫn tính vào độ phủ; ghi ở cột ngoại lệ; các TC còn lại vẫn chuyển `In Review`" |
| L-05 | Minor (Nên) | `request.md` mục Phạm vi ảnh hưởng | `.claude/agents/ai-manager.md` được sửa nhưng chưa có trong bảng → truy vết | ai-manager thêm dòng `ai-manager.md` dòng 13 vào bảng (việc của ai-manager, không cần ai-developer sửa proposed) |
| L-06 | Minor (Bắt buộc khi triển khai) | `proposed/office/ai-evals/qa-test-designer/runs/` (nếu Điều phối viên tạo trong proposed) | Hộp cát eval không phải hạ tầng | Khi triển khai chỉ chép `rubric.md`, `cases/`, `results.md`; `runs/` giữ làm bằng chứng nhưng không chép `node_modules`/file môi trường |

## Quyết định cho các điểm ai-developer nêu
1. **Thứ tự**: AIC-001 → AIC-002 (xác nhận). Đối chiếu proposed AIC-001 ↔ AIC-002 cho `qa-lead.md`, `workflow.md`, `changelog.md`: chỉ khác các hunk AIC-002 → nhất quán với vòng 1. Vì AIC-001 vòng 2 phải sửa checklist + thêm `THIRD-PARTY-NOTICES.md` + changelog, **AIC-002 phải dựng lại `office/changelog.md`** từ proposed AIC-001 vòng 2 (`qa-lead.md`, `workflow.md` chỉ dựng lại nếu AIC-001 vòng 2 động tới).
2. **`ai-manager.md`**: **Giữ**. Thân agent liệt kê đường dẫn cụ thể thuộc phạm vi Phòng AI; không thêm thì `office/references/` bị bỏ sót khi tiếp nhận/phân tích ảnh hưởng. Bổ sung vào bảng ảnh hưởng (L-05). `ai-developer.md`, `ai-qa.md`, `ai-change/SKILL.md` chỉ liệt kê loại hạ tầng chung → không cần sửa.
3. **Giấy phép MIT**: **Cần** `office/references/THIRD-PARTY-NOTICES.md` toàn văn MIT (L-02), dùng chung cho AIC-001/002; tài liệu agent đọc chỉ trỏ tới, không nhồi toàn văn.
4. **AC6 thứ tự trường**: **Chấp nhận** 4 trường đặt sau `Người viết` — đúng "giữ nguyên tên và thứ tự" của trường hiện có, ít xáo trộn nhất với TC cũ (kể cả TC có dòng `Thực thi`).
5. (thuộc AIC-002) Xem `AIC-002-qa-automation-standards/review.md`.
6. (thuộc AIC-002) Xem `AIC-002-qa-automation-standards/review.md`.

## Eval
- EVAL-TD-001: **Chờ kết quả eval** (Điều phối viên chạy; ai-qa chấm theo `rubric.md`, ghi `office/ai-evals/qa-test-designer/results.md`). Điểm trước: không có (agent chưa có golden set).
- Lưu ý khi chấm: eval chạy trên checklist vòng 1 (có L-01) — nếu TC sinh ra dán ký tự Unicode thật, coi là hệ quả của L-01 (R9), không phải lỗi riêng của agent.

## Kết luận tạm thời
**Changes Requested** — bắt buộc sửa L-01 (+L-01b), L-02 (vòng 2). Nên sửa L-03, L-04; ai-manager xử lý L-05. Nếu vòng 2 chỉ sửa đúng các điểm trên và eval EVAL-TD-001 đạt R1–R8 → ai-qa sẽ `Approved` không cần chạy lại eval (thay đổi vòng 2 chỉ là câu chữ ví dụ/thông báo giấy phép).

## Smoke check sau triển khai
Ngày: 2026-12-06 — ai-qa tự chạy, không dựa vào báo cáo của ai-developer. **Kết quả: Đạt.**

- File thật khớp `proposed/`: **Đạt**. `cmp` 10/10 file riêng của AIC-001 trùng `proposed/` AIC-001: `CLAUDE.md`, `office/references/qa-test-design-checklist.md`, `office/templates/test-case.md`, `office/templates/tc-review.md`, `.claude/agents/qa-test-designer.md`, `.claude/agents/ai-manager.md`, `.claude/skills/tc-review/SKILL.md`, `office/ai-evals/qa-test-designer/{rubric.md, results.md, cases/EVAL-TD-001-register-form.md}`. 4 file chung (`qa-lead.md`, `workflow.md`, `changelog.md`, `THIRD-PARTY-NOTICES.md`) trùng bản AIC-002 (điều kiện 2). `diff` proposed AIC-001 → file thật của 4 file này chỉ còn hunk AIC-002 (`workflow.md` dòng 54–55 + chú thích `references/` dòng 203; `changelog.md` dòng 15; `qa-lead.md` dòng 13; `THIRD-PARTY-NOTICES.md` bỏ dòng ghi chú 22–23) → mọi hunk AIC-001 còn nguyên.
- Không chép `runs/` (điều kiện 1): **Đạt**. `office/ai-evals/qa-test-designer/` chỉ có `rubric.md`, `results.md`, `cases/`. `find` toàn văn phòng (trừ `office/ai-changes/`) không có thư mục `runs`/`node_modules` hay symlink nào do AIC tạo; chỉ thấy symlink/`node_modules` sẵn có trong `tools/media/.venv-*` (virtualenv Python của công cụ media, không liên quan AIC).
- Grep tên cũ / chuỗi cấm: **Đạt**. `grep -rn` "5 vòng", "cấm hỏi", "flaky-log", "view_file", "read_url_content", ":9/api" trên `.claude/`, `office/references/`, `office/workflow.md`, `office/templates/`, `CLAUDE.md` = 0 kết quả.
- Tham chiếu `office/references/*.md`: **Đạt**. Trong `.claude/`, `office/` (trừ `ai-changes/`), `CLAUDE.md`, `training/`: `qa-test-design-checklist.md` (8 lần), `qa-automation-standards.md` (6), `THIRD-PARTY-NOTICES.md` (3) — cả 3 file tồn tại. `CLAUDE.md` dòng 12 + quy tắc 9 và `ai-manager.md` dòng 13 có `office/references/` (AC11).
- Frontmatter: **Đạt**. `qa-test-designer` (`tools: Read, Write, Edit, Glob, Grep`, `model: sonnet`), `qa-lead` (`Read, Write, Edit, Glob, Grep`, `opus`), `ai-manager` (`Read, Write, Edit, Glob, Grep`, `opus`), `tc-review/SKILL.md` (`name`, `description`, `argument-hint`) — `name` trùng tên file; file thật = proposed, và proposed đã xác minh vòng 2 là không đổi frontmatter so với bản gốc.
- Bảng gate `workflow.md` mục 2: **Đạt**. Dòng 1–53 file thật trùng proposed AIC-001 và AIC-002; bảng 10 dòng (1–9 + 6b) và cột gate không đổi. Đoạn AIC-002 thêm ở dòng 54–55 nằm dưới bảng, là hướng dẫn thực thi, không đổi gate.
- Quét byte (`python3 -I .../aiqa/scan.py`): **Đạt** — 24 file (22 file thật đã triển khai của hai AIC + `office/ai-research/README.md` + `office/ai-changes/README.md`), 0 vi phạm, tất cả UTF-8 NFC.
- Tương thích ngược: **Đạt**. Lấy ngẫu nhiên 4 TC `projects/vending-machine/04-qa/test-cases/` (TC-STK-006, TC-SOUT-009, TC-STK-004, TC-STK-010): đủ 6 trường cũ + các mục `## Điều kiện tiên quyết`/`## Dữ liệu test`/`## Các bước`, không có 4 trường mới. Toàn bộ 108/108 TC có đủ 6 trường cũ, 0/108 có `Automatable` — template mới ghi "TC tạo trước AIC-001 không bắt buộc có 4 trường dưới"; `tc-review.md` dòng 16 chỉ yêu cầu metadata cho "TC tạo từ AIC-001"; checklist mục 3 dòng 68, `tc-review/SKILL.md` dòng 15 ("chưa có — TC cũ"), `qa-automation.md` dòng 12 và `qa-automation-standards.md` dòng 10 đều có nhánh cho TC cũ → TC cũ vẫn hợp lệ.
- Việc tồn: L-07 (chạy lại EVAL-TD-001 trên checklist đã triển khai) vẫn `Chờ`, không chặn smoke check.

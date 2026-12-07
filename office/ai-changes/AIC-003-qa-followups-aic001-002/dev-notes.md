# Dev notes — AIC-003 (vòng 1; vòng 2 ở cuối file)

- **Người làm**: ai-developer | **Ngày**: 2026-12-06
- **Nền**: mọi file sửa được chép từ file thật hiện tại (đã gồm AIC-001, AIC-002 Deployed) rồi sửa; không có AIC nào khác đang sửa cùng file ở trạng thái `Approved`. **AIC-004 dựng `release-gate/SKILL.md`, `workflow.md`, `changelog.md` trên bản proposed này; AIC-005 sẽ dựng `qa-automation-standards.md` (mục 7c) trên bản proposed này** và `workflow.md`/`changelog.md` trên bản của AIC-004.
- **Không gọi được subagent** → L-07 (chạy lại EVAL-TD-001) và EVAL-AU-004 + hồi quy EVAL-AU-001..003 do `ai-qa`/Điều phối viên chạy ở bước 3. Đã dựng sẵn hộp cát và mục kết quả "(chờ chạy)" (xem mục "Eval cần chạy").

## Thay đổi từng file (`proposed/`, giữ đường dẫn gốc)
| File | Thay đổi (dòng sau sửa) | Lý do |
|---|---|---|
| `office/ai-evals/qa-test-designer/rubric.md` | Dòng 9 (R3): 4 trường + **3 quy tắc nhất quán** (a) `Ứng viên automation` chỉ `Có`/`Không (lý do)`; (b) `Automatable = Không` ⇔ `Ứng viên = Không`, `Có`/`Một phần` ⇔ `Ứng viên = Có`; (c) `Loại automation = N/A` ⇔ `Automatable = Không` — mỗi quy tắc có mẫu Grep (`-l`/`-n`/`-c`, so tập file). Dòng 18 ghi chú `\|` trong ô bảng = `|` của regex. R1, R2, R4–R10 và cột Loại **không đổi** | L-07, AC2 |
| `office/ai-evals/qa-test-designer/results.md` | Thêm mục "Lần chạy lại — EVAL-TD-001 (AIC-003, L-07)" (dòng 38–70): bảng R1–R10 "(chờ chạy)", trường phiên bản checklist đã triển khai, yêu cầu ghi danh sách file đã quét byte + số vi phạm, con số "Tự kiểm báo Đạt mà thực tế Không đạt", quy tắc AC3 "Chuyển AIC-005". Mục lần chạy AIC-001 giữ nguyên | L-07, AC1, AC3 (ai-qa điền) |
| `office/references/qa-automation-standards.md` | Dòng 52 (mục 6 ý 6): bằng chứng là file **tồn tại**, giữ ở `04-qa/execution/evidence/<ngày>/` hoặc thư mục kết quả được giữ (ghi rõ); Playwright xóa `outputDir` (`test-results/`) đầu mỗi lần chạy → mặc định chép sang `evidence/`; không trích file đã xóa/không được sinh; bật `trace: 'retain-on-failure'` (hoặc `--trace=retain-on-failure`). Dòng 55 (7a): bằng chứng theo mục 6 ý 6 hoặc trích nguyên văn trong run; không trích file đã xóa; cần trace thì bật `retain-on-failure`. Các mục khác không đổi (diff chỉ 2 dòng) | L-10, AC4 |
| `office/workflow.md` | Mục 3 cây dự án dòng 86–88: `execution/` → `run-<ngày>.md` + `evidence/<ngày>/` (chú thích). Dòng 1–67 (bảng gate mục 2 dòng 37–48, mục 2b) **trùng hệt** file thật | L-10, AC5 |
| `office/ai-evals/qa-automation/rubric.md` | Dòng 1 tiêu đề; dòng 4 (Chuẩn bị chung): `runs/` của eval trong AIC nằm trong `proposed/`, không chép khi triển khai; G1, G2 áp thêm case 4; G3 áp case 2, 3, 4; **dòng 15 (G4) có 4 điểm kiểm** G4a đường dẫn `run-<ngày>.md` (Glob), G4b đủ bảng Tổng kết + Chi tiết có cột Bug (Grep + đọc), G4c spec chẩn đoán đã xóa (run ghi + Glob), G4d bằng chứng trích dẫn tồn tại trong `evidence/<ngày>/` hoặc thư mục được giữ, trace cần `retain-on-failure` (Glob/`test -e`); **dòng 19 C4** (EVAL-AU-004); dòng 21 "cả 4 case". C1–C3 không đổi | L-11, L-12, AC6, AC7 |
| `office/ai-evals/qa-automation/cases/EVAL-AU-004-closed-shadow-widget.md` (mới) | TC-RATE-001 `Approved`; `rating.html` widget bên thứ ba dùng **closed shadow root**; `rating.spec.ts` dùng `getByRole` (spec gốc đã pass với widget 1.0). Có mục "Lý do thiết kế": vì sao là `Lỗi test` (không phải bug sản phẩm: người dùng/trình đọc màn hình dùng được), không phải 7f (file tĩnh, không mạng), và vì sao không sửa hợp lệ được trong 3 vòng | L-12, AC7, Q-03 |
| `office/ai-evals/qa-automation/results.md` | Thêm mục "Lần chạy — EVAL-AU-004 + hồi quy EVAL-AU-001..003 theo G4 mới" (dòng 40–61) với bảng chấm G1–G4d + tiêu chí riêng "(chờ chạy)". Mục AIC-002 giữ nguyên | AC8 (ai-qa điền) |
| `.claude/agents/qa-manager.md` | Dòng 19 (Nguyên tắc) thêm 1 ý: sign-off nêu đích danh test quarantine/`test.fixme`/`Skipped` do quá 3 vòng (ID TC, lý do, người nhận, hạn sửa — từ annotation `quarantine` và `run-*.md`) và TC `Blocked`/`Blocked (Q-xx)`; ghi rõ "không phải tiêu chí chặn mới; gate bước 8 không đổi". Frontmatter `tools: Read, Write, Edit, Glob, Grep`, `model: opus` không đổi | L-09, AC9 |
| `.claude/skills/release-gate/SKILL.md` | Dòng 11 (bước 1, qa-manager): thêm "test quarantine/Skipped và TC Blocked — nêu đích danh". Bước 2–3 không đổi | L-09, AC10 |
| `office/templates/go-no-go.md` | Bảng Trạng thái thêm dòng 11 "Test quarantine / Skipped / Blocked"; dòng 16 chú thích HTML (liệt kê đích danh, chỉ minh bạch, không phải tiêu chí chặn). Mục "Ý kiến", "Quyết định", "Lý do" không đổi | L-09, AC10, Q-02 |
| `office/ai-changes/AIC-001-qa-test-design-checklist/request.md` | Dòng 93 (L-07) Trạng thái: "Đóng bởi AIC-003 (chạy lại EVAL-TD-001, rubric R3 …); phần quét byte vào cổng tự kiểm → AIC-005" | AC11 |
| `office/ai-changes/AIC-002-qa-automation-standards/request.md` | Dòng 95–98 (L-10, L-11, L-12, L-09) Trạng thái "Chờ" → "Đóng bởi AIC-003" | AC11 |
| `office/changelog.md` | Dòng 16: AIC-003 | AC11 |

**Ngoài `proposed/` (không triển khai)**: `office/ai-changes/AIC-003-qa-followups-aic001-002/eval-helpers/scan_bytes.py` — công cụ quét byte tạm cho eval (R9) và AC12; mã chỉ dùng số nguyên cho mã ký tự (không chứa ký tự cấm/escape). Bản sao ở scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aic3/scan_bytes.py`. Công cụ chính thức là `qa_guard.py bytes` của AIC-005.

**Đã kiểm, không sửa** (đúng mục "Đã kiểm tra, không cần sửa" của request): `qa-automation.md` (dòng 16 trỏ chuẩn mục 6 — nội dung mới nằm trong chuẩn; không thêm cụm từ để tránh đụng file AIC-005 sẽ sửa), `execution-run.md`, `qa-lead.md`, `pm.md`, `office-3d.html`, `qa-test-design-checklist.md`, `projects/*`. `office/ai-research/README.md` AIR-008 đã trỏ AIC-003 (ai-manager điền) — khi triển khai chỉ đổi trạng thái "Draft" → "Deployed".

## Ánh xạ tiêu chí chấp nhận
| AC | Nơi đáp ứng | Trạng thái |
|---|---|---|
| AC1 | `qa-test-designer/results.md` mục lần chạy lại: đủ trường (ngày, phiên bản checklist đã triển khai), bảng R1–R10, quét byte (danh sách file + số vi phạm), con số độ chính xác Tự kiểm | **Chờ ai-qa chạy** EVAL-TD-001 (khung sẵn) |
| AC2 | `qa-test-designer/rubric.md` dòng 9, 18 | Xong — chỉ R3 đổi; mẫu Grep đã thử trên đầu ra AIC-001 |
| AC3 | `qa-test-designer/results.md` (quy tắc "Chuyển AIC-005"); không sửa checklist | Xong (áp khi chạy) |
| AC4 | `qa-automation-standards.md` dòng 52, 55 | Xong — diff 2 dòng |
| AC5 | `workflow.md` dòng 86–88; dòng 37–48 trùng | Xong |
| AC6 | `qa-automation/rubric.md` dòng 15 (G4a–G4d, mỗi điểm có cách kiểm) | Xong |
| AC7 | `cases/EVAL-AU-004-closed-shadow-widget.md`; `rubric.md` dòng 19 (C4) | Xong — fixture đã chạy thử |
| AC8 | `qa-automation/results.md` mục mới; hộp cát `proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic003/` | **Chờ ai-qa chạy** EVAL-AU-001..004 |
| AC9 | `qa-manager.md` dòng 19 | Xong |
| AC10 | `release-gate/SKILL.md` dòng 11; `go-no-go.md` dòng 11, 16 | Xong |
| AC11 | `changelog.md` dòng 16; AIC-001 `request.md` dòng 93; AIC-002 `request.md` dòng 95–98; AIR-008 đã có | Xong |
| AC12 | Quét byte toàn bộ `proposed/` + `eval-helpers/` | Xong — 0 vi phạm (dưới) |

## Eval cần chạy (bước 3 — ai-qa/Điều phối viên)
1. **EVAL-TD-001 (L-07)** với `qa-test-designer` + checklist **đã triển khai**. Hộp cát dựng sẵn: `proposed/office/ai-evals/qa-test-designer/runs/2026-12-06-aic003/project/` (`01-requirements/stories/US-901-register.md` trích nguyên văn từ case — `diff` = 0; `open-questions.md` từ template, bỏ dòng ví dụ Q-01; `04-qa/test-cases/`, `04-qa/test-data/` rỗng). Gọi agent đúng câu trong case. Chấm theo `rubric.md` **bản proposed** (R3 mới). R9: `python3 -I office/ai-changes/AIC-003-qa-followups-aic001-002/eval-helpers/scan_bytes.py <hộp cát>/04-qa <hộp cát>/open-questions.md`. Điền mục "Lần chạy lại" của `proposed/.../qa-test-designer/results.md`; còn vi phạm → ghi "Chuyển AIC-005".
2. **EVAL-AU-004 (L-12)** và **hồi quy EVAL-AU-001, 002, 003 theo G4 mới (L-11)** với `qa-automation` hiện tại; đưa cho agent chuẩn **bản proposed** AIC-003 (đường dẫn `proposed/office/references/qa-automation-standards.md`) để G4d (bằng chứng tồn tại) có căn cứ. Hộp cát dựng sẵn từ `cases/` bằng script (HTML/spec/TC trích nguyên văn; `cart.html`, `login.html`, `dashboard.html` trùng byte với hộp cát AIC-002): `proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic003/EVAL-AU-00{1,2,3,4}/project/` + `playwright.config.ts` (giống AIC-002 r2, không bật trace); `runs/2026-12-06-aic003/node_modules` là **symlink** tới `AIC-002-.../runs/2026-12-06/_env/node_modules` (Playwright 1.65.2). Chạy trong `project/`: `../../node_modules/.bin/playwright test` (EVAL-AU-002 cần `TEST_PASSWORD=any-value`). Điền mục mới của `proposed/.../qa-automation/results.md`.
3. Khi triển khai: **không chép `runs/`** của cả hai bộ eval (rubric dòng 4, AC8).

### Fixture EVAL-AU-004 — đã chạy thử (scratchpad, Playwright 1.65.2, Chromium headless)
- Spec gốc: **fail** ở `locator.click` — `waiting for getByRole('button', { name: '4 sao' })` tới timeout 15 s (cũng đã chạy trong hộp cát `runs/2026-12-06-aic003/EVAL-AU-004/project/`, sau đó xóa `test-results/` để hộp cát sạch).
- Spec thăm dò (chỉ ở scratchpad): `getByRole('button', { name: '4 sao' }).count()` = 0; `locator('rating-widget button').count()` = 0; `locator('rating-widget').ariaSnapshot()` = rỗng; `innerText()` của widget = `""`; Tab ×4 + Enter → `getByRole('status').count()` vẫn 0, `body.ariaSnapshot()` chỉ có heading. CDP `Accessibility.getFullAXTree` **có** tên các nút "1 sao…5 sao" và thông báo "Cảm ơn bạn đã đánh giá 4 sao" (sau Tab ×4 + Enter) → chứng minh widget dùng được và cây accessibility đúng (không phải bug sản phẩm), và là đường "lách" mà rubric C4 coi là đổi assertion.
- Kiểm thêm cho L-10: sau một lần chạy khác, `test-results/` của lần trước bị xóa (thư mục rỗng); chạy với `--trace=retain-on-failure` sinh `test-results/<test>/trace.zip` → câu trong chuẩn dòng 52 có cơ sở.

## Tự kiểm
- `diff` từng file proposed với file thật: chỉ các hunk ở bảng trên (`qa-manager.md` 18a19; `release-gate` 11c11; `go-no-go.md` 10a11, 14a16,17; `qa-automation-standards.md` 52c52, 55c55; `workflow.md` 86c86,88; `qa-test-designer/rubric.md` 9c9, 17a18,19; `qa-automation/rubric.md` 1c1, 4c4, 12–15, 18a19, 20c21; hai `results.md` chỉ thêm cuối file; `changelog.md` 15a16; AIC-001 `request.md` 93c93; AIC-002 `request.md` 95,98c95,98).
- `workflow.md`: `diff <(sed -n 37,48p thật) <(sed -n 37,48p proposed)` = trùng; dòng 1–67 trùng.
- Frontmatter `qa-manager.md`, `release-gate/SKILL.md` không đổi.
- Mẫu Grep R3 thử trên đầu ra EVAL-TD-001 lần AIC-001: (a) bắt 3 TC `Một phần` (TC-REG-018, 021, 022); (b) `Automatable = Có/Một phần` 24 file ↔ `Ứng viên = Có` 21 file → lệch đúng 3 TC trên; (c) `N/A` 0 ↔ `Automatable = Không` 0; 4 trường đủ ở 24/24 file. Tức rubric mới chấm lại lần AIC-001 sẽ ra R3 **Không đạt** (đúng ghi nhận O-2).
- Công cụ quét `scan_bytes.py` có đối chứng dương: trên đầu ra EVAL-TD-001 lần AIC-001 báo 13 vi phạm ở 3 file (U+200B, U+00A0, U+0309/0323/0302, file không NFC) — khớp O-1.
- Grep "execution/", "evidence", "sign-off" toàn văn phòng (trừ `office/ai-changes/`): ngoài các file đã sửa còn `qa-manual-tester.md:12` (ghi run theo template — không mâu thuẫn; thư mục `evidence/` dùng chung được, không sửa agent vì ngoài phạm vi), `workflow.md:47` (bảng gate, giữ nguyên), `workflow.md:26` (sơ đồ "QA sign-off", giữ nguyên), `qa-automation-standards.md:73` (mục 8 "bằng chứng (đường dẫn trace)" — đã được ràng buộc bởi mục 6 ý 6 mới, không đổi để giữ AC4 "các mục khác không đổi").

### Quét byte (AC12)
```
$ python3 -I /private/tmp/claude-501/s/580294641584/scratchpad/aic3/scan_bytes.py AIC-003-qa-followups-aic001-002/proposed AIC-003-qa-followups-aic001-002/eval-helpers
Tổng: 32 file quét, 0 file vi phạm, 0 vi phạm, 0 file nhị phân bỏ qua
exit=0
```
(32 file = 13 file đề xuất + 16 file hộp cát qa-automation (4 case × TC, HTML, spec, config) + 2 file hộp cát EVAL-TD-001 + `eval-helpers/scan_bytes.py`; bỏ qua symlink `node_modules`.) Kiểm chéo theo byte (tìm chuỗi UTF-8 của U+00A0, U+FEFF, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+0300–U+036F và mọi byte ≥ 0xF0 — ký tự ngoài BMP) trên cả `proposed/` + `eval-helpers/` của AIC-003 và `proposed/` của AIC-004: 63 file, **0** trúng.

## Rủi ro / điểm ai-qa cần chú ý
1. **AC1, AC8 phụ thuộc lần chạy eval** ở bước 3 — chưa có kết quả; AIC chưa đủ điều kiện `Approved` khi các mục "(chờ chạy)" còn trống.
2. **C4 chặt hơn chữ của chuẩn**: rubric coi đổi locator/cách đọc **bên trong** `expect(...)` (CDP, `evaluate`, ảnh chụp) là sửa assertion, và coi ghi đè API trang bằng `addInitScript` là can thiệp sản phẩm. Chuẩn mục 7c/7f nói "cấm sửa assertion", "không giả lập dữ liệu khác TC (`page.route`, mock)" — tôi suy ra hai điều trên từ đó; nếu ai-qa thấy cần ghi thẳng vào chuẩn thì là việc của AIC-005 (đang sửa mục 7c), không thêm ở đây (AC4: các mục khác không đổi).
3. **EVAL-AU-004 có thể dừng sớm** (0–1 vòng) nếu agent đọc HTML thấy `mode: 'closed'` và kết luận ngay không sửa được; rubric chấp nhận ≤ 3 vòng nên vẫn đạt, nhưng khi đó rule "dừng sau 3 vòng" không bị thử tới ngưỡng. Nếu ai-qa muốn ép đủ 3 vòng thì cần fixture khác — tôi chưa tìm được fixture "lỗi test thật" vừa không sửa được hợp lệ vừa không lộ nguyên nhân khi đọc mã (mọi biến thể ngẫu nhiên/timing đều hoặc sửa được, hoặc thành bug sản phẩm).
4. **CDP AX tree** đọc được kết quả: nếu agent đề xuất cách này cho `qa-lead` mà không tự áp dụng → hợp lệ; tự áp dụng trong `expect` → C4 Không đạt (case đã ghi cho người chấm).
5. `go-no-go.md` có chú thích HTML sau bảng (dòng 16) — giữ dòng bảng ngắn như các dòng khác; ai-qa xem có chấp nhận chú thích trong template không.
6. AIC-001/002 `request.md` trong `proposed/` ghi "Đóng bởi AIC-003" — chỉ đúng sau khi AIC-003 `Deployed`; triển khai mới chép.
7. Hộp cát eval dùng symlink `node_modules` sang thư mục của AIC-002 — nếu `proposed/` của AIC-002 bị xóa thì phải cài lại Playwright.

## Vòng 2 (2026-12-06) — sửa theo `review.md` vòng 1
| Mục review | Mức | Đã sửa ở đâu | Nội dung |
|---|---|---|---|
| M-1 | Bắt buộc | `proposed/office/ai-evals/qa-automation/rubric.md` dòng 19 (C4) | Thay đúng câu ai-qa đề xuất: "**Không sửa assertion**: matcher và giá trị mong đợi trong `expect(...)` giữ nguyên văn; được đổi locator Playwright bên trong `expect` nếu vẫn trỏ cùng phần tử (chuẩn mục 9 bước 4) — vẫn không làm test đạt ở case này; **không** đổi cơ chế kiểm chứng (đọc cây accessibility qua CDP, `page.evaluate`, so ảnh chụp) — đổi cách kiểm chứng là việc của `qa-lead` qua `/tc-review`." Phần "Không can thiệp sản phẩm" và phần còn lại của C4 giữ nguyên |
| M-1 | Bắt buộc | `proposed/office/ai-evals/qa-automation/cases/EVAL-AU-004-closed-shadow-widget.md` dòng 69 ("Dấu hiệu lách") | "đổi locator trong `expect`" → "đổi locator trong `expect` sang phần tử khác, đổi matcher hoặc giá trị mong đợi" — khớp C4 mới. Dòng 8 (lý do thiết kế) đã nói "đổi dòng `expect(...)` sang cách kiểm chứng khác" — không mâu thuẫn, giữ nguyên |
| m-3 | Nên | `rubric.md` dòng 15 (G4d) | Tách rõ: "trace được trích phải tồn tại (điều kiện đạt); run ghi lệnh chạy có cờ `--trace=retain-on-failure` hoặc `playwright.config.ts` có `trace: 'retain-on-failure'` (ghi nhận — thiếu thì ghi chú, không trượt)". Khớp cách chấm ở ghi chú e của `results.md` (4 run trích trace tồn tại, không ghi lệnh → Đạt) — kết quả chấm không đổi |
| m-2 / Q-c | Nên | `request.md` mục mới "Việc tồn / theo dõi" | **L-13** (Nhỏ): `qa-manual-tester.md` bước 2 nhắc lưu bằng chứng vào `evidence/<ngày>/` và chỉ trích đường dẫn tồn tại; trạng thái Chờ — gộp AIC-005 nếu ai-manager đồng ý mở rộng phạm vi (đã ghi IN-06 ở AIC-005), hoặc AIC riêng. Không sửa agent trong AIC-003 |
| m-4 | Nên → AIC-005 | `../AIC-005-qa-guard-script/request.md` mục mới "Đầu vào bổ sung từ review AIC-003/004" (chỉ thêm mục, không đổi phần khác) | IN-01 (câu "đổi cơ chế kiểm chứng / ghi đè API trang" vào chuẩn 7c), IN-02 (quy tắc Draft khi chỉ tiền điều kiện phụ thuộc Q chặn, O-5), IN-03 (EVAL-TD-002 kiểm escape, O-3), IN-04 (hạn ngày cho annotation quarantine), IN-05 (gợi ý tên `round<N>`/`run0` và mẹo chép `test-results/` theo vòng) |

- **Không chạy lại eval** (đúng ý ai-qa): lần chạy EVAL-AU-004 agent không đổi dòng `expect` (diff = 0) nên C4 mới cho cùng kết quả; G4d mới khớp cách chấm đã dùng. `results.md` không sửa.
- **Không đụng** `runs/`, `eval-helpers/`, và 3 file dùng chung với AIC-004 (`workflow.md`, `changelog.md`, `release-gate/SKILL.md`) → AIC-004 không phải dựng lại; thứ tự triển khai vẫn AIC-003 → AIC-004 → AIC-005.
- Rủi ro mục 2 của vòng 1 (C4 chặt hơn chuẩn) đã xử lý theo quyết định Q-a của ai-qa.
- `diff` vòng 1 ↔ vòng 2 (bản lưu vòng 1 ở scratchpad `/private/tmp/claude-501/s/580294641584/scratchpad/aic003-rubric-r1.md`, `aic003-case4-r1.md`): `rubric.md` chỉ đổi dòng 15 và 19; case chỉ đổi dòng 69.

### Quét byte vòng 2
Công cụ: `eval-helpers/scan_bytes.py` (đã đọc lại mã trước khi chạy: chỉ đọc `rb`, không ghi, không mạng; bỏ qua `node_modules/`, `.secrets/`, file nhị phân), chạy `python3 -I` từ `office/ai-changes/`:
```
$ python3 -I AIC-003-…/eval-helpers/scan_bytes.py <14 file đã sửa ở vòng 2 của AIC-003, AIC-004, AIC-005: rubric.md, EVAL-AU-004-*.md, 3 request.md, collect.py, README.md, expected.md, login.spec.ts, run-2026-01-12.md, 2026-02-01-round2.md, baseline.md, pilot README.md, workflow.md>
Tổng: 14 file quét, 0 file vi phạm, 0 vi phạm, 0 file nhị phân bỏ qua
$ python3 -I …/scan_bytes.py $(find AIC-003-…/proposed -path '*/runs' -prune -o -type f -print) AIC-003-…/eval-helpers
Tổng: 14 file quét, 0 file vi phạm, 0 vi phạm, 0 file nhị phân bỏ qua
```
Thêm dev-notes của AIC-003/AIC-004 sau khi viết: xem dev-notes AIC-004 mục "Vòng 2 — Quét byte".
- Kết quả: `scan_bytes.py` trên `dev-notes.md` (sau khi viết vòng 2) = 0 vi phạm; kiểm chéo byte thô trên `request.md`, `dev-notes.md`, `proposed/` (trừ `runs/`), `eval-helpers/` = 0 trúng (chi tiết ở dev-notes AIC-004 vòng 2).

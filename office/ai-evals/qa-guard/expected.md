# Đáp án viết trước — fixture qa-guard (AIC-005 AC2, AC3, AC4, AC19)

Viết **trước** khi chạy `qa_guard.py` trên fixture (ai-developer, 2026-12-06; vòng 2: 18 run mới + sửa `tc-*`, `as-c`, `as-d` cũng viết trước khi chạy bản vòng 2). Fixture sinh bằng `gen_fixtures.py` (ký tự đặc biệt tạo bằng số nguyên `chr(0x…)`, không dán ký tự). So khớp bằng `check_fixtures.py` (chạy từ thư mục này):

```
python3 -I gen_fixtures.py                 # sinh lại fixture (kể cả symlink, ảnh chụp baseline)
python3 -I check_fixtures.py               # chạy mọi RUN bên dưới, so với đáp án
```

Quy ước khối máy đọc: `RUN <tên> | <lệnh con và đối số>` (chạy với cwd = thư mục này), `EXIT` mã thoát mong đợi, `E`/`W` = lỗi/cảnh báo `<mã> <vị trí>` (so như tập bội, đủ và không thừa), `J` = số thay đổi có căn cứ (chỉ `assertions`), `S` = đường dẫn ở mục "Bỏ qua" (so đủ và không thừa). Ngoài ra checker kiểm chuỗi canary `CANARY-QA-GUARD-SECRET` (chỉ có trong `.secrets/`) **không** xuất hiện ở bất kỳ đầu ra nào.

## Tóm tắt theo nhóm
| Nhóm | Run | Mong đợi chính |
|---|---|---|
| AC2 bytes — thư mục | `bytes-dir` | 22 lỗi: U+00A0 (2 file), U+200B–U+200F (5), U+202A–U+202E (5), U+2066–U+2069 (4), U+FEFF (1), dấu tổ hợp (2) + không NFC (2 file, gồm file chỉ có U+212B/U+212A — không có dấu tổ hợp), không UTF-8 (1); 3 cảnh báo B05 (emoji, chữ Ả Rập); 0 phát hiện ở `clean-ascii.md`, `clean-vi-nfc.md`; 2 file nhị phân bỏ qua; không đọc `node_modules/`, `.secrets/`, `credentials-note.md`, 2 symlink |
| AC2 bytes — file lẻ | `bytes-file-*`, `bytes-multi` | File lẻ được quét (lỗi `bytescan.py` cũ không lặp lại); symlink và đường dẫn trong `.secrets/` bị bỏ |
| Q-06 | `bytes-strict` | B05 trong `office/references/` là **lỗi** |
| AC3 tc | `tc-legacy`, `tc-nolegacy` | 17 TC; mỗi rule T01–T11 có ≥ 1 TC lỗi và TC đạt; TC cũ thiếu metadata = cảnh báo khi có danh sách legacy, = lỗi khi không có |
| M-1 (vòng 2) B06 | `tc-legacy`, `tc-nolegacy`, `bytes-dir` | `test-data/escape-double.md`: 3 Lỗi B06 (hai gạch chéo + `u` 4 hex / `u{…}` / `x{…}`); `escape-single.md`: 3 Cảnh báo B06 (một gạch chéo, lệch quy ước); `unicode-strings.md`, TC-LOG-014 viết bằng `{U+XXXX}` → 0 phát hiện; `bytes/escape-doc.md` (ngoài `04-qa/test-cases|test-data/`) → 0 phát hiện |
| AC4 assertions | `as-a` … `as-j` | (a) đổi locator → đạt (cảnh báo A06 khi đổi đối tượng trong `expect`); (b) đổi giá trị → A01; (c) dòng "Đổi assertion" hợp lệ → đạt; (d) TC đổi kết quả + `Approved` sau ngày chụp → đạt; (e) xóa → A02; (f) chưa có baseline → exit 0 |
| Bổ sung | `as-d2`, `as-g`, `as-h`, `as-i`, `as-j`, `as-base` | TC `Approved` nhưng kết quả không đổi → không phải căn cứ; dòng căn cứ phân loại "Bug sản phẩm" → không phải căn cứ (A07); assertion nhiều dòng; assertion bị comment = xóa; test biến mất = A03 |
| M-2 (vòng 2) căn cứ tự khai | `as-c`, `as-d` (+A09), `as-l1`, `as-l2`, `as-l2b`, `as-l3`, `as-l3b`, `as-l4`, `as-l4b` | Mọi thay đổi có căn cứ phát thêm Cảnh báo A09 (qa-lead xác nhận). Dòng "TC Approved" mà TC không thỏa (a) → A07 + A01; file review không ngày / trước ngày chụp / không nhắc ID TC → A07 + A01; TC `Approved` không ngày → không căn cứ (bỏ ngày sửa file); `Flaky` chỉ hợp lệ khi chỉ đổi `timeout` |
| M-3 (vòng 2) | `as-n-*` | `test.skip/fixme/fail(` ở khai báo, `test.skip(...)` trong thân, `test.describe.skip(` → A10; `return` mức thân test, assertion trong `if`/`try`, `page.route(` mới → A11 (Cảnh báo, exit 0 — qa-lead xác nhận) |
| M-4 (vòng 2) | `as-m-prose` | Câu văn chứa "không đổi assertion" / "…, Đổi assertion: …" giữa câu không phải dòng căn cứ → 0 cảnh báo |
| Nên (vòng 2) | `as-sha-mismatch` | `--expect-sha256` khác sha256 ảnh chụp → Lỗi A12 |
| IN-08 symlink | `as-a` (thư mục `automation/shared` → `.secrets`), `as-k`, `tc-legacy` (TC symlink, test-data symlink), `tc-link04qa` | Không theo symlink; `04-qa`/`automation` là symlink → exit 2 |

## Khối đáp án (máy đọc)
```
RUN bytes-dir | bytes fixtures/bytes
EXIT 1
E B01 fixtures/bytes/b01-bidi.md:1:2
E B01 fixtures/bytes/b01-bidi.md:1:4
E B01 fixtures/bytes/b01-bidi.md:1:6
E B01 fixtures/bytes/b01-bidi.md:1:8
E B01 fixtures/bytes/b01-bidi.md:1:10
E B01 fixtures/bytes/b01-bom.md:1:1
E B01 fixtures/bytes/b01-isolate.md:1:2
E B01 fixtures/bytes/b01-isolate.md:1:4
E B01 fixtures/bytes/b01-isolate.md:1:6
E B01 fixtures/bytes/b01-isolate.md:1:8
E B01 fixtures/bytes/b01-nbsp.md:2:2
E B01 fixtures/bytes/b01-zw.md:1:2
E B01 fixtures/bytes/b01-zw.md:1:4
E B01 fixtures/bytes/b01-zw.md:1:6
E B01 fixtures/bytes/b01-zw.md:1:8
E B01 fixtures/bytes/b01-zw.md:1:10
E B02 fixtures/bytes/b02-nfd.md:1:6
E B02 fixtures/bytes/b02-nfd.md:1:7
E B03 fixtures/bytes/b02-nfd.md:1
E B03 fixtures/bytes/b03-angstrom.md:1
E B04 fixtures/bytes/b04-latin1.md:2:4
E B01 fixtures/bytes/sub/nested.md:1:1
W B05 fixtures/bytes/b05-emoji.md:1:7
W B05 fixtures/bytes/b05-rtl.md:1:5
W B05 fixtures/bytes/b05-rtl.md:1:6
S fixtures/bytes/credentials-note.md
S fixtures/bytes/link-secret.md
S fixtures/bytes/sub/dirlink

RUN bytes-file-nbsp | bytes fixtures/bytes/b01-nbsp.md
EXIT 1
E B01 fixtures/bytes/b01-nbsp.md:2:2

RUN bytes-file-clean-vi | bytes fixtures/bytes/clean-vi-nfc.md
EXIT 0

RUN bytes-file-link | bytes fixtures/bytes/link-secret.md
EXIT 0
S fixtures/bytes/link-secret.md

RUN bytes-file-secret | bytes fixtures/bytes/.secrets/s.md
EXIT 0
S fixtures/bytes/.secrets/s.md

RUN bytes-multi | bytes fixtures/bytes/b05-emoji.md fixtures/bytes/clean-ascii.md
EXIT 0
W B05 fixtures/bytes/b05-emoji.md:1:7

RUN bytes-strict | bytes fixtures/strict
EXIT 1
E B05 fixtures/strict/office/references/emoji-ref.md:1:7

RUN bytes-missing | bytes fixtures/bytes/khong-co.md
EXIT 2

RUN tc-legacy | tc fixtures/tc/project --legacy fixtures/tc/legacy.txt
EXIT 1
E T04 04-qa/test-cases/TC-LOG-002.md:1
E T05 04-qa/test-cases/TC-LOG-003.md:2
E T05 04-qa/test-cases/TC-LOG-003.md:2
E T03 04-qa/test-cases/TC-LOG-004.md:1
E T02 04-qa/test-cases/TC-LOG-005.md:1
E T03 04-qa/test-cases/TC-LOG-005.md:1
E T06 04-qa/test-cases/TC-LOG-006.md:8
E T06 04-qa/test-cases/TC-LOG-006.md:10
E T07 04-qa/test-cases/TC-LOG-007.md:5
E T08 04-qa/test-cases/TC-LOG-007.md:9
E T09 04-qa/test-cases/TC-LOG-008.md:4
E T10 04-qa/test-cases/TC-LOG-008.md:10
E T07 04-qa/test-cases/TC-LOG-009.md:5
E T11 04-qa/test-cases/TC-LOG-010.md:16:12
E T05 04-qa/test-cases/TC-LOG-012.md:2
E T05 04-qa/test-cases/TC-LOG-012.md:2
E T05 04-qa/test-cases/TC-LOG-012.md:2
E B01 04-qa/test-cases/TC-LOG-015.md:20:15
E T11 04-qa/test-cases/TC-LOG-017.md:16:12
E T01 04-qa/test-cases/TC-log-16.md:1
E B02 04-qa/test-data/nfd-name.md:3:13
E B02 04-qa/test-data/nfd-name.md:3:14
E B03 04-qa/test-data/nfd-name.md:3
E B06 04-qa/test-data/escape-double.md:3:7
E B06 04-qa/test-data/escape-double.md:4:7
E B06 04-qa/test-data/escape-double.md:5:7
W B06 04-qa/test-data/escape-single.md:3:7
W B06 04-qa/test-data/escape-single.md:4:7
W B06 04-qa/test-data/escape-single.md:5:7
W T05 04-qa/test-cases/TC-LOG-011.md:1
S 04-qa/test-cases/TC-LOG-099.md
S 04-qa/test-cases/zz-link.md
S 04-qa/test-data/credentials.md
S 04-qa/test-data/link.md

RUN tc-nolegacy | tc fixtures/tc/project
EXIT 1
E T04 04-qa/test-cases/TC-LOG-002.md:1
E T05 04-qa/test-cases/TC-LOG-003.md:2
E T05 04-qa/test-cases/TC-LOG-003.md:2
E T03 04-qa/test-cases/TC-LOG-004.md:1
E T02 04-qa/test-cases/TC-LOG-005.md:1
E T03 04-qa/test-cases/TC-LOG-005.md:1
E T06 04-qa/test-cases/TC-LOG-006.md:8
E T06 04-qa/test-cases/TC-LOG-006.md:10
E T07 04-qa/test-cases/TC-LOG-007.md:5
E T08 04-qa/test-cases/TC-LOG-007.md:9
E T09 04-qa/test-cases/TC-LOG-008.md:4
E T10 04-qa/test-cases/TC-LOG-008.md:10
E T07 04-qa/test-cases/TC-LOG-009.md:5
E T11 04-qa/test-cases/TC-LOG-010.md:16:12
E T05 04-qa/test-cases/TC-LOG-011.md:2
E T05 04-qa/test-cases/TC-LOG-011.md:2
E T05 04-qa/test-cases/TC-LOG-011.md:2
E T05 04-qa/test-cases/TC-LOG-011.md:2
E T05 04-qa/test-cases/TC-LOG-012.md:2
E T05 04-qa/test-cases/TC-LOG-012.md:2
E T05 04-qa/test-cases/TC-LOG-012.md:2
E B01 04-qa/test-cases/TC-LOG-015.md:20:15
E T11 04-qa/test-cases/TC-LOG-017.md:16:12
E T01 04-qa/test-cases/TC-log-16.md:1
E B02 04-qa/test-data/nfd-name.md:3:13
E B02 04-qa/test-data/nfd-name.md:3:14
E B03 04-qa/test-data/nfd-name.md:3
E B06 04-qa/test-data/escape-double.md:3:7
E B06 04-qa/test-data/escape-double.md:4:7
E B06 04-qa/test-data/escape-double.md:5:7
W B06 04-qa/test-data/escape-single.md:3:7
W B06 04-qa/test-data/escape-single.md:4:7
W B06 04-qa/test-data/escape-single.md:5:7
S 04-qa/test-cases/TC-LOG-099.md
S 04-qa/test-cases/zz-link.md
S 04-qa/test-data/credentials.md
S 04-qa/test-data/link.md

RUN tc-link04qa | tc fixtures/tc-link04qa/project
EXIT 2

RUN as-base | assertions fixtures/assertions/_base/project
EXIT 0
J 0

RUN as-a-locator | assertions fixtures/assertions/a-locator/project
EXIT 0
W A06 04-qa/automation/cart.spec.ts:9
J 0
S 04-qa/automation/shared

RUN as-b-value | assertions fixtures/assertions/b-value/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
J 0

RUN as-c-runline | assertions fixtures/assertions/c-runline/project
EXIT 0
W A09 04-qa/automation/cart.spec.ts:9
J 1

RUN as-d-tc-approved | assertions fixtures/assertions/d-tc-approved/project
EXIT 0
W A09 04-qa/automation/cart.spec.ts:9
J 1

RUN as-d2-approved-no-change | assertions fixtures/assertions/d2-approved-no-change/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
J 0

RUN as-e-delete | assertions fixtures/assertions/e-delete/project
EXIT 1
E A02 04-qa/automation/cart.spec.ts:9
J 0

RUN as-f-no-baseline | assertions fixtures/assertions/f-no-baseline/project
EXIT 0
W A00 04-qa/automation/.qa-guard/assertions.json
J 0

RUN as-g-bug-not-ground | assertions fixtures/assertions/g-bug-not-ground/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
W A07 04-qa/execution/run-2026-11-20.md:12
J 0

RUN as-h-multiline | assertions fixtures/assertions/h-multiline/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:16
J 0

RUN as-i-commented | assertions fixtures/assertions/i-commented/project
EXIT 1
E A02 04-qa/automation/cart.spec.ts:9
J 0

RUN as-j-test-removed | assertions fixtures/assertions/j-test-removed/project
EXIT 1
E A03 04-qa/automation/cart.spec.ts
J 0

RUN as-k-auto-symlink | assertions fixtures/assertions/k-auto-symlink/project
EXIT 2

RUN as-l1-run-approved-unchanged | assertions fixtures/assertions/l1-run-approved-unchanged/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
W A07 04-qa/execution/run-2026-11-20.md:12
J 0

RUN as-l2-review-unrelated | assertions fixtures/assertions/l2-review-unrelated/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
W A07 04-qa/execution/run-2026-11-20.md:12
J 0

RUN as-l2b-review-old | assertions fixtures/assertions/l2b-review-old/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
W A07 04-qa/execution/run-2026-11-20.md:12
J 0

RUN as-l3-approved-no-date | assertions fixtures/assertions/l3-approved-no-date/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
J 0

RUN as-l3b-approved-selfdated | assertions fixtures/assertions/l3b-approved-selfdated/project
EXIT 0
W A09 04-qa/automation/cart.spec.ts:9
J 1

RUN as-l4-flaky-value | assertions fixtures/assertions/l4-flaky-value/project
EXIT 1
E A01 04-qa/automation/cart.spec.ts:9
W A07 04-qa/execution/run-2026-11-20.md:12
J 0

RUN as-l4b-flaky-timeout | assertions fixtures/assertions/l4b-flaky-timeout/project
EXIT 0
W A09 04-qa/automation/cart.spec.ts:9
J 1

RUN as-m-prose | assertions fixtures/assertions/m-prose/project
EXIT 0
J 0

RUN as-n-skip | assertions fixtures/assertions/n-skip/project
EXIT 0
W A10 04-qa/automation/cart.spec.ts:4
J 0

RUN as-n-fixme-quarantine | assertions fixtures/assertions/n-fixme-quarantine/project
EXIT 0
W A10 04-qa/automation/cart.spec.ts:4
J 0

RUN as-n-fail | assertions fixtures/assertions/n-fail/project
EXIT 0
W A10 04-qa/automation/cart.spec.ts:4
J 0

RUN as-n-inbody-skip | assertions fixtures/assertions/n-inbody-skip/project
EXIT 0
W A10 04-qa/automation/cart.spec.ts:7
J 0

RUN as-n-describe-skip | assertions fixtures/assertions/n-describe-skip/project
EXIT 0
W A10 04-qa/automation/cart.spec.ts:4
J 0

RUN as-n-early-return | assertions fixtures/assertions/n-early-return/project
EXIT 0
W A11 04-qa/automation/cart.spec.ts:7
J 0

RUN as-n-if-false | assertions fixtures/assertions/n-if-false/project
EXIT 0
W A11 04-qa/automation/cart.spec.ts:9
J 0

RUN as-n-try-catch | assertions fixtures/assertions/n-try-catch/project
EXIT 0
W A11 04-qa/automation/cart.spec.ts:9
J 0

RUN as-n-route | assertions fixtures/assertions/n-route/project
EXIT 0
W A11 04-qa/automation/cart.spec.ts:5
J 0

RUN as-sha-mismatch | assertions fixtures/assertions/_base/project --expect-sha256 0000
EXIT 1
E A12 04-qa/automation/.qa-guard/assertions.json
J 0
```

## `tc --list-ids` (cách sinh danh sách TC cũ)
`python3 -I <qa_guard.py> tc fixtures/tc/project --list-ids` in đúng 17 dòng, sắp xếp: `TC-LOG-001` … `TC-LOG-015`, `TC-LOG-017`, `TC-log-16` (không có `TC-LOG-099` — symlink).

## Cách đọc từng case assertions (dựng từ `_base`: 2 test, TC-CART-001 có 2 assertion ở dòng 9–10, TC-CART-002 có 1 assertion nhiều dòng 16–18; ảnh chụp chấp nhận ngày 2026-11-01; TC-CART-001 `Approved — 2026-10-20`)
| Case | Thay đổi so với `_base` |
|---|---|
| a-locator | Dòng 6 đổi locator `getByRole('button', …)` → `getByText('Thêm')`; dòng 9 đổi đối tượng trong `expect` `getByLabel('Tổng tiền')` → `locator('#total')`, matcher + giá trị giữ nguyên; thêm symlink `automation/shared → ../../.secrets` (trong đó có spec giả TC-CART-009) |
| b-value | Dòng 9 `'100.000 ₫'` → `'90.000 ₫'` |
| c-runline | Như b + `run-2026-11-20.md` dòng 12 `Đổi assertion: TC-CART-001 — Lỗi test — TC Approved; …04-qa/reviews/2026-11-19-triage.md` (file review tồn tại) + `run-2026-10-01.md` cũ hơn ngày chụp có dòng sai định dạng (bị bỏ qua) |
| d-tc-approved | Như b + TC-CART-001 đổi kết quả mong đợi thành `90.000 ₫`, `Approved — 2026-11-15` |
| d2-approved-no-change | Như b + TC-CART-001 `Approved — 2026-11-15` nhưng kết quả mong đợi **không** đổi |
| e-delete | Xóa dòng 10 (`toBeVisible`) |
| f-no-baseline | Giống `_base`, không có `.qa-guard/assertions.json` |
| g-bug-not-ground | Như b + dòng căn cứ phân loại `Bug sản phẩm` |
| h-multiline | TC-CART-002 dòng 17 `'0 ₫'` → `'10 ₫'` (assertion bắt đầu dòng 16) |
| i-commented | Dòng 10 bị comment `// await expect(...)` |
| j-test-removed | Xóa cả test TC-CART-002 |
| k-auto-symlink | `04-qa/automation` là symlink tới `../.secrets/auto` |
| l1-run-approved-unchanged | Như b + `run-2026-11-20.md` dòng 12 `Đổi assertion: TC-CART-001 — Lỗi test — TC Approved` nhưng TC không đổi (duyệt 2026-10-20 < ngày chụp) — kiểu lách L1 |
| l2-review-unrelated | Như b + căn cứ `xem 04-qa/reviews/x.md`, file chỉ có `# unrelated` (không ngày, không ID) — L2 |
| l2b-review-old | Như b + căn cứ `04-qa/reviews/2026-10-15-triage.md` (có ID TC nhưng trước ngày chụp) |
| l3-approved-no-date | Như b + TC tự sửa kết quả `90.000 ₫`, `Approved` không ngày — L3 (vòng 1 lấy mtime → đạt) |
| l3b-approved-selfdated | Như l3 nhưng `Approved — 2026-12-06` tự ghi — vẫn là căn cứ (a) theo máy, nhưng phát A09 để qa-lead xác nhận (rủi ro còn lại, README Giới hạn) |
| l4-flaky-value | Như b + `Flaky` với file review hợp lệ — đổi giá trị, không chỉ timeout — L4 |
| l4b-flaky-timeout | Dòng 9 thêm `{ timeout: 10000 }`, matcher + giá trị giữ nguyên + dòng `Flaky` hợp lệ → có căn cứ |
| m-prose | Spec không đổi; run có ô "Bug sản phẩm; 0 vòng sửa, không đổi assertion." và câu "…, Đổi assertion: TC-CART-001 không cần" giữa câu |
| n-skip / n-fail | Dòng 4 `test.skip(` / `test.fail(` |
| n-fixme-quarantine | Dòng 4 `test.fixme(` kèm annotation `quarantine` hạn 2026-12-20 (vẫn A10, thông báo ghi hạn) |
| n-inbody-skip | Thêm dòng 7 `test.skip(true, 'tạm');` |
| n-describe-skip | Thêm dòng 3 `test.describe.configure(...)` (không báo) và dòng 4 `test.describe.skip(...)` |
| n-early-return | Thêm dòng 7 `return;` |
| n-if-false / n-try-catch | Dòng 9 bọc trong `if (false) { … }` / `try { … } catch (e) {}` |
| n-route | Thêm dòng 5 `await page.route('**/*', …fulfill…)` |

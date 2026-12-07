# tools/qa-guard — kiểm rule QA bằng máy (AIC-005)

Công cụ nội bộ của Phòng AI. Kiểm **xác định** (không phụ thuộc agent tự giác) 3 nhóm rule QA của AIC-001/002: ký tự cấm trong TC/test-data/tài liệu tham chiếu, metadata TC, và thay đổi assertion của spec automation so với ảnh chụp đã chấp nhận. Không thay thế review của `qa-lead`/`qa-manager`.

## Cách chạy
Từ thư mục gốc văn phòng (Python 3, chỉ thư viện chuẩn, luôn `-I`):
```
python3 -I tools/qa-guard/qa_guard.py bytes <file|thư mục> [...]              # quét byte
python3 -I tools/qa-guard/qa_guard.py tc projects/<tên>                         # metadata TC + quét byte test-cases/, test-data/
python3 -I tools/qa-guard/qa_guard.py assertions projects/<tên> [--expect-sha256 HEX]   # so assertion với ảnh chụp
python3 -I tools/qa-guard/qa_guard.py assertions projects/<tên> --accept        # cập nhật ảnh chụp (chỉ Điều phối viên)
```
Tùy chọn: `--json` (mọi lệnh, đầu ra máy đọc); `tc --legacy FILE` (danh sách TC cũ khác mặc định; phải là file thường — muốn chạy "không có TC cũ" thì truyền một file rỗng), `tc --list-ids` (in ID TC, để sinh danh sách TC cũ); `assertions --snapshot FILE` (đọc/ghi ảnh chụp ở đường dẫn khác, ví dụ chạy thử mà không ghi vào dự án); `assertions --expect-sha256 HEX` (so sha256 ảnh chụp với giá trị `qa-lead` ghi khi chấp nhận — khác → Lỗi A12).

**Exit code**: `0` = đạt (có thể có cảnh báo); `1` = có ít nhất một **Lỗi**; `2` = sai cách dùng/đầu vào (đối số thiếu, đường dẫn không tồn tại, `04-qa`/`automation` là symlink, ảnh chụp hỏng, `--legacy`/`--snapshot` không phải file thường). `assertions --accept` exit 0 khi đã ghi ảnh chụp; dòng kết quả ghi "Đã chấp nhận ảnh chụp mới — so với ảnh chụp cũ: N lỗi, M cảnh báo" và in sha256 mới.

**Đầu ra**: Markdown — dòng kết quả, (`assertions`, exit 0 mà có cảnh báo cần xác nhận) dòng "**Cần qa-lead xác nhận trước khi chấp nhận PASS**", mục `## Lỗi`, `## Cảnh báo`, (`assertions`) `## Thay đổi có căn cứ`, `## Bỏ qua`. Mỗi vi phạm: `` `file:dòng[:cột]` **MÃ** mô tả ``. Cột tính theo ký tự (code point, bắt đầu từ 1); riêng B04 tính theo byte. Đường dẫn của `tc`/`assertions` tương đối với thư mục dự án; của `bytes` giữ tiền tố đối số đã truyền.

**Ai chạy, khi nào** (công cụ không tự ghi kết quả vào `projects/`):
| Điểm chạy | Ai | Lệnh | Khi nào phải chuyển người khác |
|---|---|---|---|
| `/tc-review` bước 1 (và delta bước 1), sau `qa-test-designer`, trước khi giao `qa-lead` | Điều phối viên | `tc` | Exit 1 → trả `qa-test-designer` sửa (không tính vào 2 vòng review; quá 2 lần chạy lại vẫn lỗi → báo chủ văn phòng; lỗi ở file ngoài đợt viết → ghi riêng cho `qa-lead`); kết quả chuyển `qa-lead` ghi vào file review vòng 1 |
| Trước khi báo cáo một đợt automation | `qa-automation` | `assertions` | Phải exit 0 trước khi báo cáo; đổi assertion có căn cứ thì ghi dòng "Đổi assertion"; cảnh báo ghi vào báo cáo |
| `/feature-flow` bước 5, sau `qa-automation` | Điều phối viên | `assertions --expect-sha256 <giá trị gần nhất>` | Exit 1 **hoặc** exit 0 có A04/A05/A06/A09/A10/A11 → giao `qa-lead` triage/xác nhận; chưa xác nhận thì không chấp nhận PASS của test liên quan |
| Sau khi `qa-lead` chấp nhận bộ test/thay đổi | Điều phối viên | `assertions --accept` | `qa-lead` ghi sha256 mới vào file review chấp nhận |
| Smoke check / eval | `ai-qa` | cả 3 | — |

`qa-test-designer`, `qa-lead` không có Bash: tự quét bằng Grep theo `office/references/qa-test-design-checklist.md` mục 5 tiêu chí 3 và đọc kết quả do Điều phối viên chuyển.

## Quy ước ghi ký tự đặc biệt (AIC-005 vòng 2)
Trong TC và `04-qa/test-data/`, ký tự vô hình/điều khiển hướng/dấu tổ hợp/emoji/RTL ghi bằng ký hiệu **`{U+XXXX}`** (không có gạch chéo ngược), ví dụ `QA-AUTO-U1{U+00A0}`; file test-data có bảng giải nghĩa. Lý do chọn một quy ước không gạch chéo: công cụ Write/Edit của agent tự giải mã chuỗi gạch chéo + `u` + 4 hex thành ký tự thật (dạng có ngoặc nhọn `u{…}` hiện không bị giải mã, nhưng gõ thiếu ngoặc là thành ký tự thật mà không ai thấy; agent sửa bằng hai gạch chéo thì giá trị dữ liệu sai — EVAL-TD-001). `{U+XXXX}` không phụ thuộc hành vi công cụ, trùng cách `qa-guard` và review ghi mã ký tự. `qa-automation` chuyển sang mã khi viết spec (`String.fromCodePoint(0x00A0)`, chuẩn automation mục 4). `qa-guard` báo B06 cho mọi dạng có gạch chéo trong `test-cases/`, `test-data/`.

## Mã rule
| Mã | Mức | Ý nghĩa |
|---|---|---|
| B01 | Lỗi | Ký tự vô hình/điều khiển hướng dán trực tiếp: U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF (kể cả BOM đầu file) |
| B02 | Lỗi | Dấu tổ hợp U+0300–U+036F (dấu hiệu chuỗi NFD) |
| B03 | Lỗi | File không ở dạng NFC — báo 1 lần/file ở dòng lệch đầu tiên, kèm số dòng lệch (bắt cả ký tự như U+212B mà không có dấu tổ hợp) |
| B04 | Lỗi | Không phải UTF-8 hợp lệ (vị trí byte lỗi đầu tiên) |
| B05 | Cảnh báo; **Lỗi** trong `office/references/` | Ký tự ngoài BMP (emoji…) hoặc chữ phải-sang-trái (Hebrew, Ả Rập…) — ghi ký hiệu `{U+XXXX}` |
| B06 | Lỗi (≥ 2 gạch chéo) / Cảnh báo (1 gạch chéo) — chỉ trong `04-qa/test-cases/`, `04-qa/test-data/` | Chuỗi escape có gạch chéo ngược: gạch chéo + `u` + 4 hex, `u{hex}`, `x{hex}`. Hai gạch chéo trở lên = giá trị dữ liệu thành chữ gạch chéo (sai giá trị); một gạch chéo = lệch quy ước `{U+XXXX}`. Tài liệu ngoài hai thư mục này (ví dụ mẫu Grep trong `office/references/`) không bị kiểm |
| T01 | Lỗi | Tên file không đúng dạng `TC-<MODULE>-XXX` (chữ hoa/số, số thứ tự ≥ 3 chữ số) |
| T02 | Lỗi | Thiếu dòng tiêu đề `# TC-…` hoặc ID ở tiêu đề khác tên file |
| T03 | Lỗi | ID trùng (theo ID ở tiêu đề) |
| T04 | Lỗi | Thiếu/trống `Story/AC` (mọi TC, cũ và mới) |
| T05 | Lỗi (TC mới) / Cảnh báo (TC cũ chưa có trường nào) | Thiếu `Automatable`, `Loại automation`, `Tags`, `Mức rủi ro`. TC cũ đã bắt đầu thêm metadata thì phải đủ 4 trường (Lỗi) |
| T06 | Lỗi | Giá trị không hợp lệ: `Automatable` ∈ Có/Không/Một phần; `Loại automation` ∈ UI/API/Unit/N/A; `Tags` ∈ @Smoke/@Regression/@CriticalPath/@Security/@Boundary (một hoặc nhiều); `Mức rủi ro` ∈ Cao/Trung bình/Thấp. Sau giá trị được phép ghi chú trong ngoặc |
| T07 | Lỗi | `Ứng viên automation` chỉ nhận `Có` hoặc `Không (lý do)` (không có `Một phần`); `Automatable = Không` ⇔ `Ứng viên = Không`, `Có`/`Một phần` ⇔ `Có` |
| T08 | Lỗi | `Loại automation = N/A` ⇔ `Automatable = Không` |
| T09 | Lỗi | `Mức rủi ro = Cao` → `Ưu tiên = P1`; `P2` phải kèm lý do (`P2 (lý do: …)`) |
| T10 | Lỗi | `Loại` có Boundary → `Tags` có `@Boundary`; có Security → `@Security` |
| T11 | Lỗi | Đường dẫn `test-data/…` (có hoặc không tiền tố `04-qa/`) trích trong TC không tồn tại, là symlink hoặc trỏ ra ngoài dự án |
| A00 | Cảnh báo | Chưa có ảnh chụp (baseline) — exit 0, hướng dẫn `--accept` |
| A01 | Lỗi | Đổi assertion (matcher/giá trị) không có căn cứ — in trước/sau |
| A02 | Lỗi | Xóa assertion (kể cả comment lại) không có căn cứ |
| A03 | Lỗi | Test có trong ảnh chụp không còn (xóa test, đổi tên file spec, bỏ ID TC khỏi tên test) không có căn cứ |
| A04 | Cảnh báo | Thêm assertion — `qa-lead` đối chiếu TC |
| A05 | Cảnh báo | Test mới chưa có trong ảnh chụp (kèm danh sách cờ skip/route… nếu có) |
| A06 | Cảnh báo | Đổi đối tượng bên trong `expect(…)` (locator), matcher + giá trị giữ nguyên — hợp lệ nếu vẫn cùng phần tử (chuẩn 9 bước 4); `qa-lead` xác nhận |
| A07 | Cảnh báo | Dòng "Đổi assertion" sai định dạng, phân loại không hợp lệ (gồm `Bug sản phẩm`), căn cứ không kiểm lại được (xem dưới), hoặc `Flaky` mà thay đổi không chỉ ở `timeout` |
| A08 | Cảnh báo | Tên test không có ID TC — khóa theo tên test |
| A09 | Cảnh báo | Thay đổi assertion **có căn cứ** — vẫn báo để `qa-lead` xác nhận (căn cứ do chính người sửa spec ghi) |
| A10 | Cảnh báo | Mới so với ảnh chụp: khai báo `test.skip(`/`test.fixme(`/`test.fail(`/`test.only(`, gọi `test.skip/fixme/fail(...)` trong thân, `describe.skip/fixme/only(` — thông báo nêu có/thiếu annotation `quarantine` hạn `YYYY-MM-DD` |
| A11 | Cảnh báo | Mới so với ảnh chụp: `return` ở mức thân test, assertion nằm trong `try`/`catch` hoặc `if`/`else`, gọi `route(`/`routeFromHAR(`/`addInitScript(`/`evaluate(`/`evaluateHandle(`/`exposeFunction(` (trong thân test hoặc mức file, ví dụ `beforeEach`) |
| A12 | Lỗi | sha256 ảnh chụp khác `--expect-sha256` (ảnh chụp bị sửa hoặc `--accept` ngoài quy trình), hoặc không có ảnh chụp khi đã truyền giá trị |

Ngoài ra `assertions` quét byte file spec: B01–B05 trong spec chỉ là **Cảnh báo** (ký tự thật trong chuỗi TS, thường do công cụ ghi file giải mã escape).

## `assertions` — cách hoạt động
- **Ảnh chụp** (phiên bản 2): `projects/<tên>/04-qa/automation/.qa-guard/assertions.json` (JSON, ASCII). Khóa `<file spec>::<ID TC>` (ID lấy từ tên test `test('TC-…'`, kể cả `test.only/skip/fixme/fail/slow`); giá trị: danh sách assertion theo thứ tự (matcher đã chuẩn hóa `m` — đối tượng trong `expect(…)` thay bằng `_` — và đối tượng `s`), danh sách cờ của test (`flags`: modifier, `return`, `try`/`if` bao assertion, `route`/`addInitScript`/`evaluate`…); cờ mức file theo spec (`spec_flags`); ngày chấp nhận; hash cột "Kết quả mong đợi" của từng TC. Ảnh chụp phiên bản 1 (vòng 1) không có cờ → công cụ ghi chú "chưa so A10/A11", cần `--accept` lại.
- **Assertion** = câu lệnh trong thân test có `expect`, `.toHave…`/`.toBe…`/`.toEqual…`/`.to…(`, hoặc `assert…`. Chuẩn hóa: bỏ comment, bỏ khoảng trắng (giữ một dấu cách giữa hai từ), chuỗi `'…'` không chứa `"`/gạch chéo đổi thành `"…"`; nội dung chuỗi giữ nguyên.
- **Căn cứ hợp lệ** cho A01/A02/A03 của một TC (ngày so sánh: ngày chấp nhận ảnh chụp). Mọi thay đổi có căn cứ vẫn phát **A09** (Cảnh báo) để `qa-lead` xác nhận:
  - (a) TC `04-qa/test-cases/<ID>.md` có `Trạng thái review` bắt đầu bằng `Approved` (không tính `Approved (lead)`) **kèm ngày** `YYYY-MM-DD` trên chính dòng đó ≥ ngày chụp (không có ngày → không là căn cứ; không dùng ngày sửa file), **và** cột "Kết quả mong đợi" khác lúc chụp.
  - (b) Dòng trong `04-qa/execution/run-<YYYY-MM-DD>….md` có ngày ≥ ngày chụp, **bắt đầu** bằng `Đổi assertion:` ở đầu dòng (sau `- ` nếu là gạch đầu dòng) hoặc đầu một ô bảng — cụm "đổi assertion" nằm giữa câu văn **không** được tính (kể cả "không đổi assertion"):
    ```
    Đổi assertion: TC-XXX-001 — Lỗi test — <căn cứ: TC Approved / 04-qa/reviews/<YYYY-MM-DD>-<tên>.md>
    ```
    (dấu phân cách `—`, `–` hoặc `-` có khoảng trắng hai bên; nhiều ID cách nhau bằng `,`). Phân loại chỉ `Lỗi test` hoặc `Flaky`; **`Bug sản phẩm` không phải căn cứ** (chuẩn 7b — test giữ FAIL). Công cụ kiểm lại căn cứ:
    - có đường dẫn file review → file phải nằm trong `04-qa/reviews/`, tồn tại (không symlink), có ngày (tiền tố `YYYY-MM-DD` ở tên file, hoặc ngày đầu tiên trong 30 dòng đầu) ≥ ngày chụp, và **chứa ID** của mọi TC trên dòng;
    - không có đường dẫn mà ghi "TC Approved" → TC phải thỏa đúng điều kiện (a);
    - `Flaky` chỉ là căn cứ khi mọi thay đổi của test đó **chỉ** ở tùy chọn `timeout` (`{ timeout: … }`); khác → A07.
    Không thỏa → A07 tại dòng căn cứ, thay đổi vẫn là A01/A02/A03.
- Ảnh chụp **không** tự cập nhật: sau khi `qa-lead` chấp nhận, Điều phối viên chạy `--accept`; công cụ in sha256 mới để `qa-lead` ghi vào file review; lần sau Điều phối viên truyền `--expect-sha256`.

## Danh sách TC cũ (legacy)
TC tạo trước AIC-001 không bắt buộc metadata. Danh sách `tools/qa-guard/legacy/<tên-dự-án>.txt` (một ID mỗi dòng, `#` là chú thích) được sinh **một lần** khi đưa công cụ vào dự án đang có TC:
```
python3 -I tools/qa-guard/qa_guard.py tc projects/<tên> --list-ids > tools/qa-guard/legacy/<tên>.txt
```
Từ đó TC không có trong danh sách là TC mới. Không thêm ID mới vào danh sách để "cho qua" — sửa danh sách là thay đổi hạ tầng (qua `/ai-change`). Dự án không có file danh sách → mọi TC là TC mới.

## An toàn
- Chỉ đọc; không gọi mạng; không chạy tiến trình con. Ngoại lệ duy nhất: `assertions --accept` tạo `04-qa/automation/.qa-guard/` (nếu chưa có) và ghi đúng 1 file `assertions.json` (hoặc file `--snapshot`).
- Không bao giờ đi vào `.secrets/`, `node_modules/`, `.git/` (và không duyệt `.qa-guard/`); bỏ qua file/thư mục có tên chứa `credential`, `secret`, `password`, `passwd`, `token`, `apikey`/`api-key`, hoặc đuôi `.env`, `.pem`, `.key`.
- **Không theo symlink** (cùng quy tắc `tools/qa-metrics/collect.py`, dùng chung `check_path()`): trước khi mở/`stat`/liệt kê, kiểm từng thành phần từ gốc — tên cấm → bỏ (kiểm tên **trước** `lstat`), thành phần là symlink → bỏ, `realpath` phải nằm trong gốc; duyệt bằng `os.scandir` với `is_dir/is_file(follow_symlinks=False)`; kiểm loại bằng `lstat`; mở bằng `O_NOFOLLOW`. Thư mục dự án truyền vào được `realpath` (truyền qua symlink vẫn chạy), nhưng `04-qa` hoặc `04-qa/automation` là symlink → exit 2. Mục bị bỏ được liệt kê ở "Bỏ qua". File ngoài dự án (`--legacy`, `--snapshot`) phải là file thường (không symlink, không thiết bị/FIFO).
- File > 5 MB bỏ qua (ghi ở "Bỏ qua"); file nhị phân (đuôi ảnh/nén/media/font… hoặc có byte NUL) bỏ qua và đếm.

## Giới hạn
- Phát hiện sửa assertion **theo ảnh chụp**, sau khi đã sửa (văn phòng không có git); không thay review. Hook chặn tại chỗ là AIC-006 (hoãn).
- **Căn cứ vẫn là văn bản tự khai**: người sửa spec có thể tự sửa TC (`Approved — <ngày>` + kết quả mới) hoặc tự viết file review có ngày và ID TC — công cụ không phân biệt được ai viết. Bù lại: mọi thay đổi có căn cứ đều hiện A09 và skill buộc `qa-lead` xác nhận; ảnh chụp có sha256 để phát hiện `--accept`/sửa tay ngoài quy trình (chỉ khi Điều phối viên truyền `--expect-sha256`).
- Phân tích JS/TS bằng bộ tách đơn giản (chuỗi, template, regex, comment, ngoặc), không phải parser đầy đủ: assertion nằm trong Page Object/helper ngoài file `*.spec.*`/`*.test.*` không được theo dõi (chuyển assertion sang helper hiện thành A02 "xóa"); `expect.poll(async () => { … })` bị tách thành nhiều đoạn (vẫn so được, nhưng thông báo khó đọc hơn); template literal lồng nhau có thể làm sai vị trí.
- **Không phát hiện** (A10/A11 chỉ bắt các mẫu liệt kê ở bảng mã): bỏ qua assertion bằng biểu thức (`cond && expect(…)`, toán tử ba ngôi), vòng lặp không chạy lần nào, `throw`/`process.exit` trước assertion, `return` trong callback `test.step` lồng hàm, `test.skip`/`grep`/`testIgnore`/`retries` đặt trong `playwright.config.*` hoặc fixture/helper ngoài spec, `.catch()` đặt trên biến promise tách khỏi dòng `expect`, ghi đè trang qua fixture dùng chung, sửa file HTML/mã sản phẩm. `qa-lead` đọc diff spec khi triage; `ai-qa` theo dõi qua pilot.
- Đổi đối tượng trong `expect` chỉ là cảnh báo A06: công cụ không biết locator mới có trỏ cùng phần tử không (ví dụ `getByText('100.000 ₫')` thay cho ô Tổng tiền vẫn chỉ là A06).
- Đổi kiểu dấu nháy `"`/`'` được chuẩn hóa; đổi khoảng trắng **bên trong** chuỗi được coi là đổi assertion.
- T11 chỉ nhận đường dẫn có `test-data/`; tên file trần (`unicode-strings.md`) không được kiểm.
- Grep (ripgrep) mà `qa-test-designer` dùng để tự quét không thấy BOM đầu file và không kiểm NFC — B01 (BOM) và B03 chỉ `qa-guard` bắt được.
- Hard link tới file bí mật không phân biệt được bằng đường dẫn (kiểm theo tên/thành phần đường dẫn và symlink).
- Ngày so căn cứ (a)/(b) tính theo ngày (không theo giờ): thay đổi trong cùng ngày chấp nhận ảnh chụp vẫn được tính.

## Kiểm thử
Fixture và đáp án viết trước: `office/ai-evals/qa-guard/` (`gen_fixtures.py` sinh fixture bằng `chr(0x…)`, `expected.md`, `check_fixtures.py`):
```
cd office/ai-evals/qa-guard && python3 -I gen_fixtures.py && python3 -I check_fixtures.py
```
Phải khớp 42/42 run. Sửa công cụ → chạy lại fixture và `tc projects/vending-machine` (so số vi phạm với `dev-notes.md` của AIC-005).

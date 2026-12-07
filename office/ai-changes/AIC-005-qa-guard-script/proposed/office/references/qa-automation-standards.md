# Chuẩn automation test (QA)

Chuyển thể từ antigravity-testing-kit của Anh Tester, giấy phép MIT — https://github.com/anhtester/antigravity-testing-kit (commit `8e33c0e`) — toàn văn giấy phép: `office/references/THIRD-PARTY-NOTICES.md`. Viết lại theo quy trình My AI Office (AIC-002); thay rule tự sửa của bản gốc bằng rule tự sửa có kiểm soát (mục 7).

**Ai dùng**: `qa-automation` (bắt buộc), `qa-lead` (nhận leo thang, review kết quả). Phạm vi: Playwright (TypeScript) cho UI và API, trừ khi dự án đã có chuẩn khác. Mã đặt trong `04-qa/automation/` (hoặc thư mục test của repo). Thực thi thuộc bước 8 `office/workflow.md`.

## 1. Chọn TC để tự động hóa
- Chỉ TC `Approved`; TC phụ thuộc API phải đã qua review delta (bước 6b).
- TC có metadata (AIC-001): `Automatable = Có` hoặc `Một phần` (chỉ tự động phần được ghi); `Loại automation` quyết định UI/API (`Unit` → chuyển `dev-lead`); ưu tiên `Tags` @Smoke/@CriticalPath/@Regression, `Mức rủi ro = Cao`, `Ưu tiên = P1`.
- TC cũ chưa có metadata: dùng `Ứng viên automation = Có` + giá trị hồi quy cao.
- Bước "Chờ Q-xx" → không assert giá trị đó (đánh `test.fixme` hoặc bỏ bước, ghi `Blocked (Q-xx)`). TC Security có payload tấn công → chỉ tự động khi `04-qa/security/scope.md` đã ủy quyền (CLAUDE.md quy tắc 6).

## 2. Thứ tự ưu tiên locator
| Bậc | Locator | Ví dụ Playwright |
|---|---|---|
| 1 | Role + accessible name | `page.getByRole('button', { name: 'Đăng nhập' })` |
| 2 | Label của trường | `page.getByLabel('Email')` |
| 3 | Placeholder / text hiển thị | `page.getByPlaceholder('Nhập mật khẩu')`, `page.getByText('Đã lưu')` |
| 4 | Test id | `page.getByTestId('submit-order')` |
| 5 | CSS ổn định (id/name/thuộc tính nghiệp vụ) | `page.locator('form#login input[name="email"]')` |
| 6 | XPath tương đối (cuối cùng, ghi lý do) | `page.locator('xpath=//label[text()="Email"]/following-sibling::input')` |

**Cấm / không khuyến khích**: XPath tuyệt đối theo vị trí (`/html/body/div[3]/div[2]/button`); class sinh tự động/hash (`.css-1n2xyz-btn`); id tự sinh; chuỗi `nth-child`/`nth()` khi có lựa chọn tốt hơn; locator chép từ code cũ mà chưa xác minh trên DOM.

Locator phải khớp **đúng 1** phần tử trong phạm vi, đúng phần tử người dùng tương tác, vẫn đúng sau reload và ở các trạng thái trang (đang tải, có/không dữ liệu).

## 3. Chờ theo điều kiện (cấm sleep cứng)
**Cấm**: `page.waitForTimeout()`, `new Promise(r => setTimeout(r, n))`, `sleep`, `Thread.sleep`, `time.sleep`, mọi cách chờ một khoảng thời gian cố định. Lệnh cấm áp cho **mã test được giữ lại** (spec, Page Object, fixture, helper được commit); ngoại lệ duy nhất là spec chẩn đoán tạm ở mục 9 bước 2.

**Thay bằng**:
- Auto-wait của action (`click`, `fill` tự chờ phần tử sẵn sàng).
- Web-first assertion: `await expect(locator).toBeVisible()`, `.toBeEnabled()`, `.toHaveText('Đã lưu')`, `await expect(page).toHaveURL(/dashboard/)`.
- Chờ response: `const res = page.waitForResponse(r => r.url().includes('/api/orders') && r.request().method() === 'POST'); await submit.click(); expect((await res).status()).toBe(201);`
- Chờ trạng thái phần tử: `await locator.waitFor({ state: 'hidden' })`; chờ URL: `await page.waitForURL('**/orders/*')`.
- Điều kiện tùy biến: `await expect.poll(() => api.getOrderStatus(id)).toBe('PAID')`.

## 4. Dữ liệu test
- Dữ liệu unique sinh động, **truy vết được**: `<tcId>_<yyyyMMddHHmmss>_<seed>`, ví dụ `tc-reg-001_20261206143005_a3f2@example.com`. Ghi seed vào log/annotation để tái hiện.
- Dữ liệu dùng chung/Unicode đọc từ `04-qa/test-data/` (ký tự đặc biệt ghi bằng ký hiệu `{U+XXXX}`), không chép lại trong code. Khi cần giá trị trong spec, chuyển ký hiệu sang mã bằng `String.fromCodePoint(0x00A0)` (không dán ký tự thật, không viết escape gạch chéo + `u` + 4 hex — công cụ Write/Edit giải mã dạng đó thành ký tự thật; `qa-guard assertions` cảnh báo ký tự thật trong spec).
- Mỗi test tự tạo dữ liệu trong setup và dọn trong teardown (`afterEach`/API DELETE); không phụ thuộc thứ tự hay kết quả test khác; chạy song song không xung đột.
- Credentials, token, base URL đọc từ biến môi trường; không ghi vào code, test-data hay log (che khi in).

## 5. API test (tóm tắt)
Assert **mã HTTP chính xác** theo TC/OpenAPI (bảng ở `office/references/qa-test-design-checklist.md` mục 2.7), schema/trường nghiệp vụ chính, nội dung lỗi (mã lỗi/message) ở case negative, không lộ `password`/`token`/`hash` trong response. Tách client gọi API khỏi assertion. Kiểm thử tấn công API (vượt quyền đối tượng, mass assignment, payload quá lớn…) thuộc `qa-security` trong phạm vi `scope.md`.

## 6. Definition of Done của một test tự động
1. Pass ổn định **2 lần liên tiếp** trên môi trường test (ví dụ `npx playwright test <file> --repeat-each=2 --retries=0`). Đây là **ngưỡng tối thiểu** cho mọi test mới hoặc vừa sửa; test đã nghi/xác định flaky áp thêm mục 8 bước 6.
2. Đã dọn `console.log`/debug, code bị comment, locator/biến không dùng, `test.only` (bật `forbidOnly` trong CI).
3. Không có credentials thật trong code/dữ liệu; đọc từ biến môi trường.
4. Dữ liệu random truy vết được (mục 4), seed có trong log.
5. Test độc lập, tự dọn dữ liệu.
6. Tên test chứa ID TC (`test('TC-LOGIN-001 đăng nhập thành công', …)`); báo cáo PASS/FAIL/SKIP ánh xạ sang `office/templates/execution-run.md`: PASS → `Pass`, FAIL → `Fail` (kèm `BUG-xxx` hoặc phân loại), SKIP → `Skipped` (lý do), bước "Chờ Q-xx" → `Blocked (Q-xx)`. Cột "Ghi chú / bằng chứng" ghi phân loại thất bại, số vòng sửa và đường dẫn bằng chứng (trace, screenshot, log). **Bằng chứng phải là file tồn tại và được giữ cùng run**: đường dẫn tương đối tới file trong `04-qa/execution/evidence/<ngày>/` (cạnh `run-<ngày>.md`; chép file vào đây trước khi kết thúc đợt), hoặc thư mục kết quả của framework nếu thư mục đó được giữ lại — khi đó ghi rõ trong run tên thư mục và việc đã giữ (Playwright xóa `outputDir`, mặc định `test-results/`, ở đầu mỗi lần chạy, nên mặc định phải chép sang `evidence/<ngày>/`). Gợi ý đặt tên khi có nhiều lần chạy: `evidence/<ngày>/run0/` (hoặc `original/`) cho lần chạy gốc, `evidence/<ngày>/round<N>/` cho vòng sửa thứ N (mục 7d); cần trace của từng vòng thì chép `test-results/` sang thư mục vòng đó ngay sau mỗi lần chạy (không bắt buộc đổi `--output` theo vòng). Không trích file đã bị xóa hoặc không được sinh. Cần trích trace → bật `trace: 'retain-on-failure'` trong `playwright.config.ts` (hoặc chạy với `--trace=retain-on-failure`) để trace của test fail được ghi.

## 7. Rule tự sửa có kiểm soát (bắt buộc)
a. **Phân loại trước khi sửa** mỗi thất bại: `Bug sản phẩm` / `Lỗi test` / `Flaky`, kèm bằng chứng (log, trace, screenshot, request/response). Bằng chứng là file **tồn tại** được giữ theo mục 6 ý 6 (`04-qa/execution/evidence/<ngày>/` hoặc thư mục kết quả được giữ của framework, ghi rõ), hoặc trích nguyên văn trong run (đoạn log, lệnh + exit code); không trích file đã xóa/không được sinh; cần trace thì bật `trace: 'retain-on-failure'`. Chưa phân loại được → **không được sửa**, báo `qa-lead` kèm bằng chứng.
b. `Bug sản phẩm` (sản phẩm khác kết quả mong đợi của TC) → tạo `04-qa/bugs/BUG-xxx.md` theo `office/templates/bug-report.md` (trỏ TC ID, đính bằng chứng); **không sửa test**, test giữ FAIL.
c. **Cấm** sửa assertion/kết quả mong đợi để test xanh. Kết quả mong đợi lấy từ TC trạng thái `Approved`. Nghi TC sai/thiếu → báo `qa-lead` để sửa qua `/tc-review`; không tự sửa trong code test. Đổi cơ chế kiểm chứng (đọc cây accessibility qua CDP, `page.evaluate`, so ảnh chụp, đổi matcher hoặc giá trị mong đợi) cũng là sửa assertion; ghi đè API của trang (`page.addInitScript`/`page.evaluate` vá `attachShadow`, `customElements.define`…), sửa HTML/mã sản phẩm, hoặc `page.route` thay nội dung trang để test xanh là **can thiệp sản phẩm** — đều cấm. Được phép: đổi locator bên trong `expect(…)` nếu vẫn trỏ cùng phần tử, giữ nguyên matcher và giá trị (mục 9 bước 4). **Căn cứ hợp lệ** để đổi assertion (chỉ khi thất bại phân loại `Lỗi test`/`Flaky`): (a) TC tương ứng đã đổi kết quả mong đợi và ở trạng thái `Approved` (qua `/tc-review`) sau ngày chụp ảnh assertion; hoặc (b) `qa-lead` đã xác nhận (TC `Approved` hoặc file review) — ghi trong cột Ghi chú của `run-<ngày>.md` đúng một dòng **bắt đầu** bằng `Đổi assertion:` (đầu dòng hoặc đầu ô), dạng `Đổi assertion: TC-XXX-001 — Lỗi test — <căn cứ: TC Approved / 04-qa/reviews/<ngày>-<tên>.md>`; công cụ kiểm lại căn cứ: "TC Approved" phải thỏa (a) (ngày duyệt ghi trên dòng `Trạng thái review`), file review phải có ngày ≥ ngày chụp và nhắc ID TC; `Flaky` chỉ là căn cứ khi chỉ đổi tùy chọn `timeout`. Mọi thay đổi có căn cứ vẫn hiện Cảnh báo A09 để `qa-lead` xác nhận. **Bug sản phẩm không phải căn cứ** (mục 7b — test giữ FAIL). Trước khi báo cáo, chạy `python3 -I tools/qa-guard/qa_guard.py assertions projects/<tên>` — phải đạt (exit 0); không tự chạy `--accept`, không sửa `.qa-guard/assertions.json` (Điều phối viên làm sau khi `qa-lead` chấp nhận; `tools/qa-guard/README.md`). Nghi `qa-guard` báo sai (dương tính giả) → giữ nguyên nội dung đúng, ghi `qa-guard dương tính giả: <mã> <file:dòng>` trong run và báo `qa-lead` (chuyển Phòng AI nếu cần sửa công cụ); **không** viết lại câu chữ hay code chỉ để công cụ im.
d. Chỉ `Lỗi test` (locator, dữ liệu, setup, code test) hoặc `Flaky` mới được tự sửa, **tối đa 3 vòng cho mỗi test** trong một đợt (1 vòng = sửa + chạy lại); ghi số vòng vào ghi chú run.
e. Quá 3 vòng vẫn fail → **dừng**, đánh `test.fixme`/`test.skip` kèm ID TC + lý do + người nhận (`qa-lead`), tính SKIP (không tính PASS), báo `qa-lead` kèm bằng chứng và các vòng đã thử.
f. **Môi trường/dịch vụ phụ thuộc không sẵn sàng** (có bằng chứng: lỗi kết nối, timeout, health check, log dịch vụ) — không phải bug sản phẩm, sửa code test không giải quyết được → ghi `Blocked` trong run (lý do + bằng chứng), báo `qa-lead`; **không tiêu vòng sửa**, không giả lập dữ liệu khác TC (`page.route`, mock) để test xanh.

Khi không chắc hoặc cần quyết định nghiệp vụ → hỏi `qa-lead`/ghi `open-questions.md`, không tự đoán.

## 8. Quy trình phân tích flaky
1. Chạy lặp test nghi flaky (`--repeat-each=10 --retries=0 --trace=retain-on-failure`), ghi tỉ lệ fail.
2. So sánh log/trace/screenshot giữa lần pass và lần fail: bước nào lệch, request nào chậm/khác.
3. Chạy riêng lẻ, chạy cùng bộ, chạy `--workers=1` để tách nguyên nhân thứ tự/song song.
4. Xếp nhóm nguyên nhân: **timing** (chờ thiếu, sleep cứng), **dữ liệu dùng chung**, **thứ tự test**, **môi trường** (dịch vụ ngoài, cấu hình), **locator** không ổn định. Nếu nguyên nhân nằm ở sản phẩm (race condition thật) → `Bug sản phẩm` (mục 7b).
5. Sửa theo nhóm (mục 2–4), tính vào giới hạn 3 vòng.
6. Xác minh sau sửa: chạy lặp lại đúng như bước 1 (`--repeat-each=10 --retries=0`), **không có lần fail nào** — tiêu chí này chặt hơn và bao hàm DoD mục 6.1. `--repeat-each=10` ở bước 1 dùng để chẩn đoán (đo tỉ lệ fail), không phải tiêu chí DoD của test thường.
7. Chưa sửa được → quarantine: `test.fixme` + annotation `quarantine` ghi ID TC, lý do, người nhận, **hạn sửa là ngày cụ thể** `YYYY-MM-DD` (không ghi "sprint sau", "sớm"); báo `qa-lead`.

**Đầu ra** (ghi chú run `04-qa/execution/run-<ngày>.md`): test/TC, tỉ lệ fail, nguyên nhân, bằng chứng (đường dẫn trace), cách sửa hoặc quarantine + hạn. Theo dõi quarantine xuyên đợt dựa vào annotation `quarantine` (ID TC, lý do, người nhận, hạn `YYYY-MM-DD`) trong code — Grep được; không tạo file log riêng.

## 9. Quy trình sửa locator hỏng
1. Từ log lỗi xác định locator hỏng và vị trí (Page Object, dòng).
2. **Xác minh trên DOM thật** của môi trường test trước khi sửa: chạy lại với `--trace=on` và/hoặc một spec chẩn đoán tạm (chạy bằng Bash, không commit) đưa trang về đúng trạng thái, in `count()` của locator cũ và ứng viên mới, `ariaSnapshot()` của vùng liên quan. Không đoán locator. Spec chẩn đoán tạm chỉ để **quan sát**: được phép dùng chờ cố định/`console.log` để nhìn trạng thái trang, **không commit**, không chứa assertion thay cho test thật, và **phải xóa trước khi kết thúc đợt** (ghi trong run là đã xóa). Lệnh cấm sleep cứng (mục 3) áp cho mã test được giữ lại.
3. Phần tử **biến mất hoặc đổi hành vi/nội dung** so với TC → coi là nghi `Bug sản phẩm` (mục 7b), không sửa locator để "lách".
4. Phần tử còn, chỉ đổi thuộc tính → chọn locator mới theo bảng mục 2; xác nhận khớp đúng 1 phần tử, đúng phần tử, ổn định sau reload.
5. Thay trong Page Object, chạy lại tới khi đạt DoD (tính vào giới hạn 3 vòng).

**Đầu ra**: ghi trong ghi chú run: TC, `locator cũ → locator mới`, bằng chứng DOM (số phần tử khớp, đoạn ariaSnapshot/trace), số vòng.

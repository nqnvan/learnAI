# Checklist thiết kế test case (QA)

Chuyển thể từ antigravity-testing-kit của Anh Tester, giấy phép MIT — https://github.com/anhtester/antigravity-testing-kit (commit `8e33c0e`) — toàn văn giấy phép: `office/references/THIRD-PARTY-NOTICES.md`. Viết lại theo quy trình My AI Office (AIC-001).

**Ai dùng**: `qa-test-designer` (bắt buộc khi viết TC), `qa-lead` (soát ở review vòng 1), `qa-manager` (tham khảo ở vòng 2). Đây là tài liệu tham chiếu, không thay quy trình: định dạng vẫn là **mỗi TC một file** `04-qa/test-cases/TC-<MODULE>-XXX.md` theo `office/templates/test-case.md`, truy vết tới ID AC của dự án (mặc định `US-XXX-ACn`), review 2 vòng (qa-lead → qa-manager), câu hỏi ghi `open-questions.md` (`office/workflow.md` mục 2b).

**Cách dùng**
1. Liệt kê mọi trường nhập trong story/AC, xác định loại trường (mục 1).
2. Với mỗi trường có ràng buộc: chọn điểm kiểm phù hợp, viết **≥ 1 TC positive và ≥ 2 TC negative/boundary**; mỗi trường có TC validation riêng, không gộp nhiều trường vào một TC.
3. Cân nhắc tình huống nâng cao (mục 2) phù hợp với story; bỏ qua nhóm không áp dụng và ghi lý do ngắn trong mục "Tự kiểm".
4. Giá trị ràng buộc (độ dài, định dạng, giới hạn) **lấy từ AC**. AC không nói → ghi `open-questions.md` theo mục 2b (giá trị thường: Chặn = Không, dùng đề xuất mặc định; chính sách xác thực: xem mục 4).
5. Điền metadata (mục 3), chạy cổng tự kiểm (mục 5) trước khi chuyển `Draft` → `In Review`.

Dữ liệu test luôn là giá trị cụ thể (`qa.user01@example.com`, "nhập 256 ký tự vào Tên (max 255)"), không viết "nhập dữ liệu hợp lệ". Dữ liệu dùng chung/Unicode đặc biệt đặt trong `04-qa/test-data/`, viết bằng **ký hiệu `{U+XXXX}`** (mục 2 ý 5), file phải tồn tại.

## 1. Checklist theo 15 loại trường

| # | Loại trường | Điểm kiểm |
|---|---|---|
| 1 | Text (tên, địa chỉ…) | Bắt buộc/tùy chọn · độ dài min−1/min/max/max+1 · chỉ khoảng trắng (kể cả NBSP `{U+00A0}`, zero-width `{U+200B}`) · khoảng trắng đầu/cuối có được trim · ký tự đặc biệt `<>&"'` lưu và hiển thị đúng (được escape) · tiếng Việt có dấu/emoji (mục 2.5) · chuỗi dạng script/SQL bị từ chối hoặc lưu nguyên văn và hiển thị dạng text (mục 4) |
| 2 | Email | Hợp lệ `qa.user+01@example.com` · thiếu `@` · thiếu domain/TLD (`qa@`, `qa@example`) · nhiều `@` · dấu chấm đầu/cuối/liền nhau ở phần trước `@` · độ dài max/max+1 (mặc định 254 nếu AC không nói → Q-xx) · hoa/thường và khoảng trắng đầu/cuối · email đã tồn tại (nếu unique) |
| 3 | Phone | Chỉ chữ số · đầu số hợp lệ (`+84`, `0`…) theo AC · độ dài min/max ± 1 · chữ cái xen lẫn · ký tự phân cách `-` `.` khoảng trắng: chấp nhận/chuẩn hóa/từ chối · số đã tồn tại (nếu unique) |
| 4 | Date / DateTime | Đúng định dạng theo AC (`dd/MM/yyyy`, ISO 8601) · ngày không tồn tại `31/02/2026`, `31/04/2026` · năm nhuận `29/02/2024` hợp lệ, `29/02/2025` không · min/max (quá khứ/tương lai) · múi giờ: giá trị lưu và hiển thị nhất quán · nhập tay so với chọn bằng picker |
| 5 | Number / Currency | min−1/min/max/max+1 · 0 và số âm · số chữ số thập phân, cách làm tròn · không phải số (`abc`, `1e3`, `--1`) · tràn số (`99999999999999999999`) · số 0 đầu (`007`) · phân cách nghìn/thập phân theo locale (`1.000,50` so với `1,000.50`) · đơn vị tiền tệ |
| 6 | Dropdown / Select | Giá trị mặc định · mọi option lưu đúng · option disabled không chọn được · bắt buộc mà chưa chọn · giá trị ngoài danh sách gửi qua API bị từ chối · dropdown phụ thuộc (cha → con) reset khi đổi cha |
| 7 | Checkbox / Radio | Trạng thái mặc định · check/uncheck lưu đúng · bắt buộc (ví dụ đồng ý điều khoản) · nhóm radio chỉ chọn được 1 · bấm vào nhãn cũng đổi trạng thái |
| 8 | File Upload | Định dạng hợp lệ/không hợp lệ · đổi đuôi giả (`.exe` đổi thành `.jpg`) bị phát hiện theo nội dung/MIME · dung lượng max−1/max/max+1 · file 0 KB · tên file Unicode/ký tự đặc biệt/rất dài · nhiều file và giới hạn số lượng · kéo thả so với nút chọn · hủy giữa chừng. File mẫu đặt trong `04-qa/test-data/` và phải tồn tại |
| 9 | Password | Độ dài min/max ± 1 · **mỗi** yêu cầu thành phần (hoa, thường, số, ký tự đặc biệt) một TC negative riêng · hiện/ẩn mật khẩu · xác nhận mật khẩu khớp/không khớp · dán (paste) cho phép hay chặn · khoảng trắng đầu/cuối · mật khẩu không xuất hiện trong URL, log, thông báo lỗi. Giá trị chính sách: mục 4 |
| 10 | Textarea | Độ dài max/max+1 và bộ đếm ký tự (nếu có) · xuống dòng được giữ khi hiển thị · thẻ HTML hiển thị dạng text · chỉ khoảng trắng/xuống dòng · nội dung dài: cuộn/resize đúng |
| 11 | OTP / MFA | Đúng độ dài, chỉ chữ số · tự nhảy ô kế tiếp, Backspace lùi ô · dán cả chuỗi OTP · OTP hết hạn · nhập sai vượt số lần cho phép → khóa · gửi lại OTP: OTP cũ vô hiệu, giới hạn tần suất (429). Giá trị thời hạn/số lần/tần suất: mục 4 |
| 12 | Date Range / Time Picker | Ngày kết thúc < ngày bắt đầu · bắt đầu = kết thúc · vượt khoảng tối đa (max 30 ngày → thử 31) · trùng khung giờ với bản ghi khác · giới hạn quá khứ/tương lai · khoảng qua nửa đêm/đổi múi giờ |
| 13 | Rich Text (WYSIWYG) | Thẻ/thuộc tính nguy hiểm (`<script>`, `<iframe>`, `onerror=`) bị lọc khi lưu và khi hiển thị · dán nội dung có định dạng/ảnh từ Word/web · bộ đếm tính theo văn bản thô hay HTML (theo AC) · định dạng cơ bản (đậm, danh sách, link) giữ nguyên sau lưu · nội dung chỉ có thẻ rỗng (`<p></p>`) coi là rỗng |
| 14 | Multi-select / Tag input | Số tag tối đa max/max+1 · tag trùng (kể cả khác hoa/thường) · xóa tag bằng Backspace và nút X · tag có ký tự đặc biệt/Unicode · tag rỗng/chỉ khoảng trắng · thứ tự tag sau lưu |
| 15 | Range Slider / Stepper | Không vượt min/max khi kéo/bấm · nhập tay giá trị lệch bước (step) · nhập tay và kéo/bấm cho cùng kết quả · phím mũi tên/Home/End/PageUp · giá trị hiện tại hiển thị đúng |

## 2. Tình huống nâng cao

Chọn nhóm phù hợp với story; mỗi nhóm áp dụng nên có ít nhất 1 TC (thường `Loại: Negative` hoặc `UI`).

1. **Bấm gửi hai lần (double submit)** — double-click nút Lưu/Gửi, bấm Enter liên tiếp, gửi lại khi đang xử lý. Mong đợi: chỉ tạo **1** bản ghi, nút bị vô hiệu khi đang gửi; API: request trùng không tạo bản ghi thứ hai (409 hoặc idempotent theo AC).
2. **Hai người cùng sửa một bản ghi (concurrent edit)** — 2 tab/2 tài khoản mở cùng bản ghi, A lưu trước, B lưu sau. Mong đợi theo AC: B nhận cảnh báo xung đột (409) hoặc quy tắc "lưu sau thắng" được ghi rõ; không mất dữ liệu âm thầm.
3. **Hết phiên giữa chừng (session timeout)** — đang điền form thì token/phiên hết hạn, rồi bấm gửi. Mong đợi: không lưu dữ liệu khi chưa xác thực (401), chuyển đăng nhập, sau đăng nhập lại có/không giữ dữ liệu theo AC. Thời gian hết phiên: mục 4.
4. **Mạng mất/chậm khi submit** — tắt mạng hoặc giả lập mạng chậm (DevTools throttling) đúng lúc gửi. Mong đợi: thông báo lỗi rõ, không treo giao diện, gửi lại không tạo bản ghi trùng; timeout/retry theo AC.
5. **Unicode** — dùng dữ liệu trong `04-qa/test-data/unicode-strings.md` (tạo nếu chưa có), ví dụ:
   - tiếng Việt dựng sẵn NFC `Nguy{U+1EC5}n` và tổ hợp NFD `Nguye{U+0302}{U+0303}n`: tìm kiếm/so trùng cho kết quả nhất quán theo AC;
   - emoji `{U+1F600}`, emoji ghép ZWJ `{U+1F468}{U+200D}{U+1F469}{U+200D}{U+1F467}`: đếm độ dài và cắt chuỗi không làm vỡ ký tự;
   - chữ phải-sang-trái `{U+0645}{U+0631}{U+062D}{U+0628}{U+0627}`, ký tự điều khiển hướng `{U+202E}` (RLO); chữ CJK `{U+4E2D}{U+6587}`;
   - khoảng trắng đặc biệt `{U+00A0}` (NBSP), `{U+200B}` (ZWSP) trong trường bắt buộc.

   **Quy ước ghi ký tự đặc biệt (AIC-005)**: trong TC và `04-qa/test-data/`, mỗi ký tự vô hình/điều khiển hướng/dấu tổ hợp/emoji/RTL ghi bằng ký hiệu **`{U+XXXX}`** (chữ `U`, dấu `+`, 4–6 chữ số hex in hoa, trong ngoặc nhọn; một ký hiệu = một ký tự), ví dụ `QA-AUTO-U1{U+00A0}` là chuỗi 11 ký tự có NBSP ở cuối. Ký hiệu **không có gạch chéo ngược**: công cụ Write/Edit tự giải mã chuỗi gạch chéo + `u` + 4 hex thành ký tự thật, nên không dùng escape có gạch chéo trong TC/test-data (kể cả dạng có ngoặc nhọn — tránh hai quy ước song song và lỗi khi gõ thiếu ngoặc). File test-data có bảng "Ký hiệu → nghĩa" (ví dụ `{U+00A0}` = NBSP). `qa-automation` chuyển ký hiệu sang mã khi viết spec (chuẩn automation mục 4). Nếu tự quét (mục 5 tiêu chí 3) thấy **ký tự thật** thì thay bằng ký hiệu `{U+XXXX}` tương ứng — **không** thêm gạch chéo (thêm gạch chéo làm giá trị dữ liệu thành chữ gạch chéo, sai giá trị; `qa-guard` báo B06).
6. **Điều hướng bằng bàn phím (a11y cơ bản)** — Tab/Shift+Tab theo thứ tự hợp lý; Enter/Space kích hoạt nút, checkbox; Esc đóng hộp thoại; viền focus nhìn thấy được; lỗi validation được đọc/hiển thị gần trường và trường lỗi nhận focus.
7. **Mã HTTP status cho API** — assert **mã chính xác** kèm nội dung lỗi (mã lỗi/message), không chỉ status. Mã lấy từ AC/OpenAPI; chưa duyệt thì ghi "(giả định)" (bước 6b).

| Mã | Assert khi |
|---|---|
| 200 | GET/PUT/PATCH thành công, có body |
| 201 | POST tạo mới thành công (có ID/`Location`) |
| 204 | DELETE (hoặc PUT) thành công, không body; GET lại tài nguyên đã xóa → 404 |
| 400 | Payload sai cú pháp JSON, thiếu trường bắt buộc, sai kiểu dữ liệu |
| 401 | Không có token, token sai hoặc hết hạn |
| 403 | Có token hợp lệ nhưng vai trò không đủ quyền (case phân quyền của story) |
| 404 | Tài nguyên không tồn tại hoặc đã xóa |
| 409 | Xung đột: trùng giá trị unique, phiên bản cũ khi concurrent edit, double submit |
| 422 | Đúng cú pháp nhưng vi phạm quy tắc nghiệp vụ/validation (phân biệt 400/422 theo OpenAPI; chưa rõ → Q-xx Chặn = Không) |
| 429 | Vượt giới hạn tần suất (gửi lại OTP, đăng nhập sai liên tục) |
| 500 | **Không được** xảy ra: đầu vào sai phải trả 4xx; bất kỳ 5xx nào với đầu vào hợp lệ hoặc sai đều ghi bug |

## 3. Metadata automation

Bốn trường trong `office/templates/test-case.md` (bắt buộc với TC tạo từ AIC-001 trở đi; TC cũ bổ sung khi được sửa lần tới):

| Trường | Giá trị | Ghi chú |
|---|---|---|
| `Automatable` | Có / Không / Một phần | Một phần: tự động hóa được một số bước, còn lại kiểm tay (ghi rõ bước nào) |
| `Loại automation` | UI / API / Unit / N/A | `N/A` khi `Automatable = Không` |
| `Tags` | @Smoke / @Regression / @CriticalPath / @Security / @Boundary | Một hoặc nhiều |
| `Mức rủi ro` | Cao / Trung bình / Thấp | Theo phân tích rủi ro trong `04-qa/test-strategy.md` |

Quy tắc nhất quán:
- `Ứng viên automation` (trường của template) chỉ nhận **`Có`** hoặc **`Không (lý do)`** — **không** có giá trị `Một phần`. `Automatable = Không` ⇔ `Ứng viên automation = Không (lý do)`; `Automatable = Có` hoặc `Một phần` ⇔ `Ứng viên automation = Có` (phần kiểm tay ghi ở `Automatable = Một phần (bước …)`).
- `Mức rủi ro = Cao` → `Ưu tiên = P1` (P2 phải ghi lý do); `@Smoke`/`@CriticalPath` thường đi với P1.
- `Loại = Boundary` → có `@Boundary`; `Loại = Security` → có `@Security`.

## 4. Ranh giới bảo mật và chính sách xác thực

- Chuỗi dạng XSS/SQLi (`<script>alert(1)</script>`, `' OR 1=1--`) trong checklist chỉ là **kiểm tra validation đầu vào cơ bản** ở mức thiết kế TC: nhập một giá trị qua UI/API thông thường và kỳ vọng ứng dụng từ chối hoặc lưu nguyên văn, hiển thị dạng text. Không viết bước dò quét, fuzzing, vượt quyền hay khai thác.
- TC `Loại: Security` có payload tấn công hoặc kỹ thuật khai thác chỉ được giao thực thi khi `04-qa/security/scope.md` đã được chủ văn phòng ủy quyền bằng văn bản (CLAUDE.md quy tắc 6); việc thực thi thuộc `qa-security`/`qa-pentest`. Ghi rõ trong mục Ghi chú của TC: "Thực thi khi có scope.md".
- **Password, OTP/MFA, phiên, khóa tài khoản**: giá trị chính sách (độ dài, thành phần, thời hạn OTP, số lần sai, thời gian khóa, thời gian hết phiên) **lấy từ AC**. AC chưa có → ghi `open-questions.md` với **Chặn? = Có** (chính sách xác thực, `office/workflow.md` mục 2b); **không tự đặt giá trị**, không dùng "giá trị phổ biến". Bước phụ thuộc ghi "Chờ Q-xx"; TC chỉ kiểm chính sách đó giữ `Draft` (Blocked) và báo `qa-lead`.

## 5. Cổng tự kiểm (trước khi chuyển `Draft` → `In Review`)

`qa-test-designer` rà **toàn bộ TC của đợt viết**, ghi kết quả vào mục `## Tự kiểm` của `04-qa/test-cases/_traceability.md` (ngày, danh sách TC, Đạt/Không đạt từng tiêu chí, ngoại lệ có lý do). Có tiêu chí "Không đạt" → sửa trước, không chuyển `In Review`. Ngoại lệ: TC phụ thuộc câu hỏi Chặn = Có (ví dụ chính sách mật khẩu — mục 4) giữ `Draft` (Blocked), ghi "Chờ Q-xx"; TC đó **vẫn tính vào độ phủ** (tiêu chí 4) và được ghi ở cột ngoại lệ của mục `## Tự kiểm` — không coi là "Không đạt"; các TC còn lại của đợt vẫn chuyển `In Review`. "Phụ thuộc" nghĩa là **kết quả mong đợi** của TC cần giá trị chưa chốt (ví dụ TC kiểm độ dài mật khẩu tối thiểu). TC chỉ cần giá trị đó ở **điều kiện tiên quyết/bước chuẩn bị** (ví dụ cần "một mật khẩu hợp lệ" để luồng tạo tài khoản chạy, còn kết quả chính là biên email hay dung lượng ảnh) **không** giữ `Draft`: chuyển `In Review`, bước đó ghi "Chờ Q-xx", khi thực thi ghi `Blocked (Q-xx)`. Mọi TC trong đợt áp cùng cách hiểu này.

1. **ID**: mỗi ID `TC-<MODULE>-XXX` không trùng trong `04-qa/test-cases/` và khớp tên file.
2. **Bước ↔ kết quả**: mỗi dòng bảng "Các bước" có đúng một kết quả mong đợi tương ứng (1-1), kiểm chứng được (giá trị, thông báo, mã HTTP cụ thể), không viết "hoạt động bình thường".
3. **Dữ liệu cụ thể**: mọi dữ liệu là giá trị thật; dữ liệu dùng chung/Unicode tham chiếu file trong `04-qa/test-data/` (file tồn tại), ký tự đặc biệt viết bằng ký hiệu `{U+XXXX}` (mục 2 ý 5), không dán ký tự thật, không dùng escape có gạch chéo. **Tự quét bằng Grep** trước khi ghi `Đạt`: chạy công cụ Grep trên `04-qa/test-cases/` và `04-qa/test-data/` với mẫu `[\x{00A0}\x{200B}-\x{200F}\x{202A}-\x{202E}\x{2066}-\x{2069}\x{FEFF}\x{0300}-\x{036F}]` (ký tự vô hình, điều khiển hướng, dấu tổ hợp NFD) và `[\x{10000}-\x{10FFFF}\x{0590}-\x{08FF}\x{FB1D}-\x{FDFF}\x{FE70}-\x{FEFC}]` (emoji, chữ phải-sang-trái) — phải ra 0 dòng; ghi số dòng tìm thấy vào mục `## Tự kiểm` (ghi số, không chép mẫu). Mẫu tìm kiếm của Grep viết bằng `\x{…}` (dạng này công cụ không giải mã; chỉ dùng làm mẫu Grep, không dùng trong dữ liệu). Thấy dòng nào → thay ký tự thật bằng ký hiệu `{U+XXXX}`, không thêm gạch chéo. Grep không thấy BOM đầu file và không kiểm NFC, nên sau khi đợt viết xong, Điều phối viên chạy `python3 -I tools/qa-guard/qa_guard.py tc projects/<tên>` (quét byte + metadata mục 3, tiêu chí 1 và 5) trước khi giao `qa-lead`; có lỗi → sửa rồi chạy lại (`tools/qa-guard/README.md`). `qa-guard` còn báo B06: hai gạch chéo + `u`/`x{` = Lỗi (giá trị sai), một gạch chéo = Cảnh báo (lệch quy ước).
4. **Độ phủ trường**: mỗi trường có ràng buộc có ≥ 1 TC positive và ≥ 2 TC negative/boundary; mỗi AC có ≥ 1 positive + ≥ 1 negative.
5. **Metadata và truy vết**: mỗi TC có `Story/AC` theo quy ước ID AC của dự án (mặc định `US-XXX-ACn`; dự án cũ có thể dùng dạng khác, ví dụ `US-15 AC-15-01`), truy vết được tới story; `_traceability.md` đã cập nhật AC → TC; đủ 4 trường metadata (mục 3) và nhất quán với `Ưu tiên`, `Ứng viên automation`.

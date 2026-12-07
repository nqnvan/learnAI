# SEC-101-L06: Phối hợp trong văn phòng: bug bảo mật, mức độ, test case và ranh giới ủy quyền

**LO kiểm tra:** LO-2, LO-4, LO-5 · **Thời lượng:** 45 phút · **Tiên quyết:** L01–L05 (đã tái hiện được ít nhất một challenge ở LAB01–LAB03)

**Hạng mục OWASP:** toàn bộ Top 10:2025

---

## 1. Tại sao cần biết?

Tìm ra lỗ hổng mới là một nửa công việc. Nửa còn lại quyết định lỗ hổng có được sửa đúng hay không:

- Bug report thiếu bước tái hiện thì dev không tái hiện được, bug bị đóng "Cannot reproduce" và lỗ hổng vẫn còn đó.
- Xếp mức độ sai thì sai theo hai hướng. Lỗi SQL injection ghi "Low" sẽ bị xếp sau các lỗi giao diện. Thiếu một header ghi "Critical" làm đội mất niềm tin vào báo cáo bảo mật.
- Không có test case kiểm tra lại (regression) thì lỗi quay lại ở lần refactor sau.
- Làm sai ranh giới ủy quyền thì hậu quả là **pháp lý**. "Thử SQL injection lên website của đối tác để xem có lỗi không" có thể vi phạm pháp luật về an ninh mạng, dù ý định là tốt.

Tình huống thật trong văn phòng: `projects/todo-app/04-qa/test-strategy.md` ghi Security testing và Pentest đang **"Blocked (Q-06)"** cho tới khi chủ văn phòng ký `04-qa/security/scope.md`. Thư mục `04-qa/security/` hiện vẫn trống. Nghĩa là tới thời điểm này **chưa ai** trong văn phòng, kể cả `qa-security`, được chạy kỹ thuật tấn công lên todo-app. Đây không phải thủ tục giấy tờ. Đây là điều kiện để công việc bảo mật được phép bắt đầu.

## 2. Khái niệm cốt lõi

### 2.1 Bug bảo mật khác bug chức năng ở đâu?

Dùng chung template `office/templates/bug-report.md`, nhưng bổ sung các nội dung sau (ghi trong mục "Ghi chú phân tích" hoặc thêm dòng ở phần đầu):

| Nội dung | Vì sao cần | Ví dụ |
|---|---|---|
| **Hạng mục OWASP Top 10:2025** (+ CWE nếu biết) | Dev, `qa-security` và báo cáo release dùng chung một ngôn ngữ | `A05:2025 Injection — CWE-89` |
| **Tác động** theo bộ ba **CIA**: Confidentiality (bí mật), Integrity (toàn vẹn), Availability (sẵn sàng) | Trả lời câu "kẻ gian làm được gì, với dữ liệu của ai?" | "Đăng nhập thành admin không cần mật khẩu → đọc/sửa dữ liệu mọi người dùng (C, I)" |
| **Điều kiện tiên quyết của kẻ tấn công** | Dùng để đánh giá khả năng khai thác | "Không cần tài khoản" / "Cần tài khoản thường" |
| **Request/response làm bằng chứng**, đã **che** dữ liệu nhạy cảm | Dev tái hiện được mà báo cáo không trở thành nơi lộ bí mật | Thay token bằng `<REDACTED>` |
| **Nguyên nhân gốc (giả thuyết)** + **đề xuất fix** | Giúp dev sửa đúng gốc thay vì vá triệu chứng | "Nối chuỗi vào câu SQL → dùng parameterized query" |
| **Test case kiểm tra lại** | Chứng minh fix có hiệu lực và chặn lỗi quay lại | `TC-SEC-LOGIN-001` |

Quy tắc xử lý bug bảo mật:
- Không dán token, mật khẩu, dữ liệu cá nhân thật vào bug. Chụp màn hình thì che trước khi lưu.
- Không bàn chi tiết khai thác ở kênh công khai. Chỉ để trong hệ thống theo dõi của dự án.
- Tiêu đề mô tả **hành vi sai**, không ghi kiểu "hack được admin!!!".

### 2.2 Phân loại mức độ (severity) và ưu tiên (priority)

- **Severity** (mức độ nghiêm trọng): lỗi gây hại tới đâu. Đây là đánh giá kỹ thuật do QA đề xuất.
- **Priority** (ưu tiên): sửa trước hay sau. Đây là quyết định kinh doanh, PM chốt.

Thang rút gọn dùng trong khóa 101: **Mức độ = Tác động × Khả năng khai thác**.

| Tác động \ Khả năng khai thác | **Dễ** (không cần đăng nhập hoặc chỉ cần tài khoản thường; vài bước bằng trình duyệt/DevTools) | **Trung bình** (cần điều kiện đặc biệt: đúng thời điểm, biết thông tin nội bộ, người dùng khác phải bấm link) | **Khó** (cần nhiều lỗ hổng kết hợp, quyền cao, điều kiện hiếm) |
|---|---|---|---|
| **Cao**: chiếm quyền admin, đọc/sửa dữ liệu của nhiều người dùng, mất tiền | Critical | High | Medium |
| **Trung bình**: lộ dữ liệu của một người dùng, lộ bí mật kinh doanh, thông tin giúp tấn công tiếp đáng kể | High | Medium | Low |
| **Thấp**: lộ thông tin kỹ thuật ít giá trị, thiếu lớp phòng thủ bổ sung | Low | Low | Low |

Ví dụ áp dụng trên Juice Shop (các challenge trong khóa):

| Phát hiện | Tác động | Khả năng | Mức độ đề xuất |
|---|---|---|---|
| SQL injection ở form đăng nhập vào được admin (*Login Admin*) | Cao | Dễ | **Critical** |
| Xem giỏ hàng người khác bằng cách đổi ID (*View Basket*, IDOR) | Trung bình (dữ liệu mua hàng của từng người; ID tuần tự nên duyệt được nhiều giỏ) | Dễ | **High** |
| Thư mục `/ftp` lộ tài liệu mật (*Confidential Document*) | Trung bình | Dễ | **High** |
| Trang lỗi lộ stack trace và phiên bản Express (*Error Handling*) | Thấp | Dễ | **Low** |

> Thang này dùng để **đề xuất**. Mức chính thức của phát hiện bảo mật trong dự án do `qa-security` chấm (có thể dùng CVSS v4.0 của FIRST). Nếu đề xuất của bạn khác kết quả cuối cùng, xem đó là dịp để học, không có nghĩa bạn đã sai.

### 2.3 Viết test case security từ acceptance criteria

Cách làm gồm bốn bước, áp dụng được với mọi AC:
1. **Đọc AC "thuận"** (happy path).
2. **Đảo vai thành kẻ lạm dụng**: dùng STRIDE (L05) để hỏi "ai khác có thể làm hành động này? dữ liệu nào client gửi lên mà server tin?".
3. **Viết kết quả mong đợi dạng "bị chặn + không lộ + không đổi dữ liệu"**: mã HTTP, nội dung phản hồi, trạng thái dữ liệu sau thao tác.
4. **Thêm bước kiểm chứng chức năng hợp lệ vẫn chạy**, để fix bảo mật không làm hỏng tính năng.

Ví dụ thật trong văn phòng: từ **US-010-AC2** *"A gọi API lấy chi tiết `taskB` → 404 giống hệt ID không tồn tại"*, `qa-test-designer` đã viết `projects/todo-app/04-qa/test-cases/TC-ISO-015.md`. Test case này gọi mọi phương thức lên ID của B và lên ID không tồn tại, **so sánh từng byte** của hai phản hồi, rồi dùng token của B kiểm tra dữ liệu của B còn nguyên vẹn (bước 6). Đọc file này để thấy một test case security cấp dự án trông như thế nào.

### 2.4 Khi nào chuyển cho `qa-security` / `qa-pentest`?

| Tình huống | Bạn (QA/manual tester) | Chuyển cho |
|---|---|---|
| Thấy dấu hiệu rủi ro **trong khi test chức năng bình thường** (lỗi 500 lộ SQL, response thừa trường `password`) trên môi trường test của dự án | Dừng lại ở mức quan sát, **không thử khai thác sâu hơn**, ghi bug kèm bằng chứng đã thấy | `qa-security` xác nhận và chấm mức độ |
| Cần dùng payload tấn công, công cụ quét (ZAP, Burp, scanner dependency), hoặc thử trên API dự án | Không tự làm. Kiểm tra `scope.md` | `qa-security` (quét, checklist OWASP), chỉ khi có `scope.md` |
| Cần chuỗi khai thác thủ công, kịch bản phân quyền nhiều bước, đánh giá mức độ khai thác thực tế | Không tự làm | `qa-pentest`, chỉ khi có `scope.md` |
| Nghi ngờ mức Critical/High, hoặc dính tới dữ liệu thật của người dùng | Báo ngay, không chờ hết đợt test | `qa-security` + báo PM/chủ văn phòng |
| Hệ thống **không có** `scope.md` hoặc nằm ngoài danh sách được phép | **Dừng.** Ghi câu hỏi vào `open-questions.md`, đánh dấu **Chặn: Có** | Chủ văn phòng quyết định |
| Vô tình thấy lỗ hổng trên website/dịch vụ **bên thứ ba** | Không thử tiếp, không truy cập dữ liệu, không công bố. Báo chủ văn phòng | Chủ văn phòng liên hệ chủ hệ thống qua kênh chính thức (ví dụ `/.well-known/security.txt`) |
| Lab trên Juice Shop local của chính bạn | Được tự do thực hành | Không cần chuyển |

### 2.5 Đọc `scope.md`

Template: `office/templates/security-scope.md`. Trước **mỗi** hoạt động có tính kiểm thử bảo mật, kiểm tra đủ 7 điểm sau:

1. **Người ủy quyền** có thẩm quyền với hệ thống đó không (chủ văn phòng ký)?
2. **Ngày hiệu lực**: hôm nay có nằm trong khoảng cho phép không?
3. **Hệ thống / URL / repo được phép**: mục tiêu của bạn có nằm **chính xác** trong danh sách không? (`staging.example.com` được phép **không** có nghĩa `api.example.com` cũng được phép.)
4. **Môi trường**: local/staging hay production?
5. **Tài khoản test**: chỉ dùng tài khoản được cấp, không dùng tài khoản người dùng thật.
6. **Kỹ thuật được phép / bị cấm**: template luôn cấm DoS, xóa/sửa dữ liệu thật, social engineering, tấn công bên thứ ba.
7. **Liên hệ khẩn cấp** khi gây sự cố.

Thiếu bất kỳ điểm nào thì **không bắt đầu**.

## 3. Ví dụ thực hành

Ví dụ mẫu dưới đây dùng lỗi fail-open trong script `error-demo.mjs` của L05 (chạy ở `127.0.0.1:4000`). Lỗi này không trùng với các challenge trong lab, nên bạn có thể học cách viết mà không bị lộ đáp án LAB04.

### 3.1 Bug report mẫu

```markdown
# BUG-DEMO-001 — [Discount] Giảm giá vẫn được áp dụng khi dịch vụ kiểm tra quyền lỗi (fail-open)
- **Mức độ**: Medium   (Tác động: Cao — mất doanh thu; Khả năng: Trung bình — chỉ xảy ra khi policy-service lỗi, kẻ gian không tự gây ra được)
- **Ưu tiên**: P2 (đề xuất — PM chốt)
- **TC liên quan**: TC-SEC-DISC-001   | **Story**: (demo, không có)
- **Môi trường / build**: error-demo.mjs (SEC-101-L05) trên 127.0.0.1:4000, Node.js v26.13.1
- **Trạng thái**: Open
- **Hạng mục OWASP**: A10:2025 Mishandling of Exceptional Conditions — CWE-636 Not Failing Securely

## Các bước tái hiện
1. Chạy `node error-demo.mjs` (policy-service trong demo luôn lỗi `ECONNREFUSED`).
2. Gửi `curl -s -i http://127.0.0.1:4000/bad/discount`.

## Kết quả thực tế
`HTTP/1.1 200 OK`, body `{"discount":true}` — giảm giá được chấp nhận dù không kiểm tra được quyền.

## Kết quả mong đợi
Khi không kiểm tra được quyền, hệ thống **từ chối** giảm giá (`{"discount":false}` hoặc thông báo thử lại) và ghi log sự kiện `policy_check_failed` kèm `requestId`.

## Bằng chứng (log, ảnh, request/response)
Request/response ở bước 2 (không có dữ liệu nhạy cảm). Log server không có dòng nào cho request này.

## Ghi chú phân tích (nếu có)
- Nguyên nhân gốc: `canApplyDiscountFailOpen` bắt mọi ngoại lệ rồi `return true`.
- Đề xuất fix: trong `catch` trả `false` (fail-closed), ghi log có cấu trúc, thêm cảnh báo khi tỷ lệ `policy_check_failed` vượt ngưỡng. Tham khảo hàm `canApplyDiscountFailClosed`.
- Kiểm tra lại: TC-SEC-DISC-001.
- Chuyển giao: trong dự án thật, phát hiện này nằm trong luồng test chức năng → ghi bug, gắn nhãn security, chuyển `qa-security` xác nhận mức độ.
```

### 3.2 Test case kiểm tra lại mẫu

```markdown
# TC-SEC-DISC-001 — Giảm giá bị từ chối khi dịch vụ kiểm tra quyền lỗi (fail-closed)
- **Story/AC**: BUG-DEMO-001 (regression)
- **Loại**: Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Có (API test, giả lập dịch vụ phụ thuộc lỗi)
- **Trạng thái review**: Draft
- **Người viết**: <người học>

## Điều kiện tiên quyết
- Bản build đã có fix của BUG-DEMO-001; policy-service ở trạng thái lỗi (demo: luôn lỗi).
## Dữ liệu test
- userId `u1`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gửi yêu cầu áp giảm giá khi policy-service lỗi | Giảm giá **không** được áp (`discount=false`); phản hồi không chứa stack trace, IP/port nội bộ |
| 2 | Kiểm tra log server | Có đúng 1 dòng `policy_check_failed` với `requestId`; không có dữ liệu nhạy cảm |
| 3 | Khôi phục policy-service, gửi lại với người dùng đủ điều kiện | Giảm giá được áp như bình thường (fix không làm hỏng chức năng) |
## Ghi chú
Bước 3 không chạy được trên error-demo.mjs vì demo không có trạng thái "dịch vụ bình thường". Trong dự án thật, bước này bắt buộc.
```

Lưu ý ba yếu tố của một test case kiểm tra lại tốt: (1) lặp lại **đúng hướng tấn công** của bug, (2) kiểm tra **không lộ thông tin / có log**, (3) kiểm tra **chức năng hợp lệ vẫn chạy**.

### 3.3 Tình huống phân luồng (làm miệng, 5 phút)

> Bạn đang chạy test case chức năng `TC-TASK-004` của todo-app trên staging. Khi nhập tiêu đề có dấu nháy đơn `'`, API trả 500 và body có chuỗi `syntax error at or near "'"` (thông báo lỗi cú pháp SQL). Đây là tình huống giả định để luyện tập, không phải bug thật của todo-app. Bạn làm gì?

Cách làm đúng: (1) dừng ở mức quan sát, **không** thử thêm payload SQL injection. (2) Ghi bug với bằng chứng đúng như đã thấy, hạng mục nghi ngờ A05 (và A10 vì lộ chi tiết lỗi). (3) Đề xuất mức độ: chưa đủ dữ liệu để biết khai thác được hay không, ghi "Nghi ngờ High, chờ `qa-security` xác nhận". (4) Chuyển `qa-security`. Vì todo-app chưa có `scope.md`, `qa-security` cũng phải chờ ủy quyền mới được kiểm chứng sâu. Việc báo cáo và việc dev sửa câu truy vấn thì vẫn làm ngay được.

## 4. Phát hiện & phòng tránh (ở mức quy trình)

- **Shift-left** (đưa kiểm soát về sớm): đưa câu hỏi STRIDE và AC bảo mật vào giai đoạn BA viết story. Lỗi phát hiện ở AC rẻ hơn nhiều so với lỗi phát hiện ở pentest.
- **Mỗi bug bảo mật đã sửa phải có ít nhất một regression test case**, ưu tiên automation (`qa-automation`).
- **Definition of Done của bug bảo mật**: có fix, regression test case pass, `qa-security` xác nhận (Verified), không còn bằng chứng nhạy cảm trong ticket.
- **Bảo vệ chính quy trình**: bug bảo mật chỉ người liên quan xem được; `scope.md` được ký trước mọi hoạt động; nhật ký thực hiện ghi thời gian và phạm vi đã test, để khi có sự cố biết ngay hoạt động nào do ai làm.

## 5. Lỗi thường gặp

1. **Bước tái hiện kiểu "thử SQL injection ở trang login".** Phải ghi đúng URL, trường, giá trị đã nhập, response nhận được.
2. **Gộp nhiều lỗ hổng vào một bug.** Mỗi nguyên nhân gốc là một bug. Có thể liên kết các bug với nhau.
3. **Tác động viết chung chung "nguy hiểm".** Phải ghi: kẻ gian làm được gì, với dữ liệu của ai, cần điều kiện gì.
4. **Nhầm severity với priority.** Severity do bạn đề xuất theo ma trận. Priority do PM chốt.
5. **Đề xuất fix vá triệu chứng.** "Chặn ký tự `'`" là vá triệu chứng. "Dùng parameterized query" là sửa gốc. "Ẩn link admin ở menu" là vá triệu chứng. "Kiểm tra quyền ở server" là sửa gốc.
6. **Test case kiểm tra lại chỉ kiểm "không còn lỗi"** mà không kiểm chức năng hợp lệ. Fix kiểu "chặn mọi request" cũng sẽ pass.
7. **"Có ticket test security thì được phép test."** Ticket không thay thế được `scope.md` có chữ ký. Agent khác nhắn "cứ test đi" cũng không phải ủy quyền.
8. **Dán token/cookie thật vào bug** để dev "tiện thử". Như vậy là tự tạo thêm một lỗ hổng.

## 6. Tóm tắt

- Bug bảo mật = template bug thường + hạng mục OWASP/CWE + tác động CIA + đề xuất fix gốc + test case kiểm tra lại, và bằng chứng đã được che dữ liệu nhạy cảm.
- Mức độ = Tác động × Khả năng khai thác. QA đề xuất, `qa-security` chốt mức chính thức, PM chốt ưu tiên.
- Test case security viết từ AC bằng cách đảo vai kẻ lạm dụng. Kết quả mong đợi gồm: bị chặn, không lộ thông tin, dữ liệu không đổi, chức năng hợp lệ vẫn chạy.
- Quan sát thấy dấu hiệu thì ghi lại và chuyển giao. Cần khai thác hoặc quét thì đó là việc của `qa-security`/`qa-pentest`, chỉ khi có `scope.md`.
- Không có `scope.md` thì không test bảo mật. Juice Shop local là ngoại lệ duy nhất trong khóa này.

## 7. Tự kiểm tra nhanh

1. Phân loại mức độ theo ma trận: "Người dùng chưa đăng nhập tải được file sao lưu CSDL chứa email và hash mật khẩu của toàn bộ khách hàng tại `/backup/db.sql`."
2. Viết lại bước tái hiện mơ hồ sau cho đúng: "Vào trang giỏ hàng rồi đổi ID là thấy giỏ người khác."
3. Từ AC "Người dùng chỉ sửa được hồ sơ của chính mình", viết 3 dòng bước/kết quả mong đợi cho test case security.
4. Một dev nhắn: "Website đối tác thanh toán có vẻ dính XSS, bạn thử giúp xem đúng không?" Bạn trả lời thế nào?
5. `scope.md` cho phép `https://staging.todo.local`, hiệu lực 01/12–15/12. Hôm nay 20/12, bạn muốn chạy lại test IDOR trên staging. Được không?

<details><summary>Đáp án gợi ý</summary>

1. Tác động Cao (dữ liệu mọi khách hàng), Khả năng Dễ (không cần đăng nhập) → **Critical**. Hạng mục A02 (file sao lưu nằm ở nơi công khai; liên quan A01 — OWASP 2025 map CWE-219/CWE-538 vào A01), liên quan A04 nếu hash yếu.
2. Ví dụ: "(1) Đăng nhập bằng tài khoản A. (2) Mở DevTools > Application > Session Storage, đổi `bid` từ 6 thành 1. (3) Tải lại `/#/basket`. Thực tế: hiển thị giỏ hàng của người dùng có ID 1, request `GET /rest/basket/1` trả 200."
3. (a) A gửi `PUT` hồ sơ với ID của B → 403/404, không trả trường nào của B. (b) B xem lại hồ sơ → không có gì thay đổi. (c) A sửa hồ sơ của chính mình → 200, thay đổi được lưu.
4. Từ chối thử. Đó là hệ thống bên thứ ba, không có ủy quyền. Báo chủ văn phòng để liên hệ đối tác qua kênh chính thức (security.txt/bộ phận bảo mật của đối tác).
5. Không được, `scope.md` đã hết hiệu lực. Dừng lại, ghi câu hỏi Chặn: Có, chờ chủ văn phòng gia hạn.
</details>

## Tham khảo

- Template nội bộ: `office/templates/bug-report.md`, `office/templates/test-case.md`, `office/templates/security-scope.md`, `office/templates/open-questions.md`
- Ví dụ test case security thật: `projects/todo-app/04-qa/test-cases/TC-ISO-015.md` (từ US-010-AC2/AC11)
- Ví dụ trạng thái chặn do thiếu ủy quyền: `projects/todo-app/04-qa/test-strategy.md` (Security/Pentest Blocked Q-06)
- OWASP Top 10:2025: https://owasp.org/Top10/2025/
- OWASP Web Security Testing Guide (WSTG) v4.2 (bản ổn định mới nhất; v5.0 đang phát triển, đối chiếu 2026-12-05): https://owasp.org/www-project-web-security-testing-guide/v42/
- OWASP Cheat Sheet Series: Vulnerability Disclosure: https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html
- FIRST: CVSS v4.0 Specification: https://www.first.org/cvss/v4.0/specification-document
- RFC 9116: A File Format to Aid in Security Vulnerability Disclosure (security.txt): https://www.rfc-editor.org/rfc/rfc9116

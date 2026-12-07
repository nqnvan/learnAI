# SEC-101-L05: Thiết kế an toàn, logging & xử lý ngoại lệ

**LO kiểm tra:** LO-1, LO-2, LO-3, LO-4 · **Thời lượng:** 45 phút · **Tiên quyết:** L01–L04

**Hạng mục OWASP Top 10:2025:** A06 Insecure Design · A09 Security Logging and Alerting Failures · A10 Mishandling of Exceptional Conditions

> ⚠️ Ranh giới: phần thực hành chỉ chạy trên Juice Shop local (`http://localhost:3000`) hoặc script mẫu chạy trên `127.0.0.1` của chính bạn. Phần threat modeling làm **trên giấy** với tài liệu của `projects/todo-app` — đọc tài liệu thì được, nhưng không thử tấn công hệ thống todo-app (chưa có `scope.md`).

---

## 1. Tại sao cần biết?

Scanner tự động tìm khá tốt SQL injection hay thư viện lỗi thời. Nhưng có ba loại lỗi mà scanner gần như **không thấy**, còn QA lại ở vị trí tốt nhất để phát hiện:

1. **Lỗi thiết kế / logic nghiệp vụ**: ví dụ cho phép đặt số lượng âm để được hoàn tiền, cho dùng một mã giảm giá vô hạn lần. Code có thể "đúng theo spec", nhưng **spec thiếu**. QA đọc user story và AC hằng ngày, nên là người hỏi được câu "nếu người dùng làm ngược thì sao?".
2. **Thiếu log và cảnh báo**: khi bị tấn công, đội không biết, hoặc biết sau vài tháng. Báo cáo của ngành nhiều năm liền cho thấy thời gian phát hiện xâm nhập thường tính bằng tháng.
3. **Xử lý lỗi sai**: khi một dịch vụ phụ thuộc sập, hệ thống "cho qua luôn" (fail-open), hoặc in stack trace ra cho người dùng.

Ví dụ trong `projects/todo-app`, các AC sau chính là kiểm soát của bài này:
- **US-002-AC5**: khóa tạm 15 phút sau 5 lần sai mật khẩu. Đây là quyết định **thiết kế** chống brute force (A06/A07). Thiếu AC này thì code hoàn hảo đến đâu cũng không có cơ chế khóa.
- **US-010-AC11**: ID sai định dạng *"không lộ stack trace/câu SQL"*. Đây là A10.
- Tech design: *"pino với `redact` cho cookie, set-cookie, `*.password`; không log body của `/api/auth/*`"*. Đây là A09 (không ghi dữ liệu nhạy cảm vào log).

## 2. Khái niệm cốt lõi

### 2.1 A06:2025 Insecure Design: thiết kế không an toàn

**Định nghĩa:** điểm yếu nằm ở **thiết kế/kiến trúc**: thiếu hẳn một kiểm soát bảo mật cần có, hoặc logic nghiệp vụ không định nghĩa các chuyển trạng thái "không mong muốn". OWASP phân biệt:
- **Insecure design** (thiết kế thiếu): *"một thiết kế không an toàn không thể sửa bằng một hiện thực hoàn hảo"*. Ví dụ: spec không có giới hạn số lần đặt lại mật khẩu.
- **Insecure implementation** (hiện thực sai): thiết kế đúng nhưng code sai. Ví dụ: spec có khóa 5 lần, code đếm sai.

**Business logic flaw** (lỗ hổng logic nghiệp vụ): dùng tính năng đúng như được tạo ra nhưng theo cách nhà thiết kế không lường trước:
- Số lượng âm hoặc bằng 0 trong giỏ hàng, giá trị đánh giá 0 sao khi UI chỉ cho 1–5.
- Bỏ qua một bước trong quy trình nhiều bước (gọi thẳng API bước 3 mà không qua bước 2 thanh toán).
- Dùng lại mã giảm giá, gửi hai request đồng thời để rút tiền hai lần (**race condition**: điều kiện tranh chấp).
- Chỉ kiểm tra ở frontend (nút bị disable), backend không kiểm tra lại.

**Threat modeling** (mô hình hóa mối đe dọa): hoạt động có hệ thống để tìm "cái gì có thể sai" **trước khi code**. Ở mức nhập môn, dùng bốn câu hỏi của Threat Modeling Manifesto:
1. Chúng ta đang xây cái gì? (vẽ luồng dữ liệu đơn giản)
2. Điều gì có thể sai? (dùng STRIDE để gợi ý)
3. Chúng ta sẽ làm gì với nó? (thêm AC, thêm kiểm soát)
4. Chúng ta đã làm đủ tốt chưa? (test case kiểm chứng)

**STRIDE rút gọn** (mô hình của Microsoft, mỗi chữ cái là một loại mối đe dọa). Bảng dưới diễn đạt theo câu hỏi QA:

| Chữ | Mối đe dọa (EN → VI) | Câu hỏi QA đặt cho một tính năng | Thường dẫn đến hạng mục |
|---|---|---|---|
| **S** | Spoofing: giả mạo danh tính | Có cách nào làm như thể mình là người khác không? (đoán mật khẩu, dùng lại token cũ) | A07 |
| **T** | Tampering: sửa đổi trái phép | Dữ liệu nào client gửi lên mà server tin luôn? (giá, `owner_id`, `role`) | A01, A05, A08 |
| **R** | Repudiation: chối bỏ hành vi | Nếu ai đó xóa dữ liệu rồi chối, ta có log để chứng minh không? | A09 |
| **I** | Information disclosure: lộ thông tin | Lỗi, response, file nào lộ nhiều hơn mức cần? | A01, A02, A04, A10 |
| **D** | Denial of service: từ chối dịch vụ | Có giới hạn nào (số lần, kích thước, tần suất) không? Chỉ **xem thiết kế** có giới hạn hay chưa. Khóa này không dạy cách gây DoS | A06, A10 |
| **E** | Elevation of privilege: leo thang quyền | Người dùng thường có chạm được chức năng admin không? | A01 |

### 2.2 A09:2025 Security Logging and Alerting Failures: lỗi ghi log và cảnh báo bảo mật

**Định nghĩa:** hệ thống không ghi lại đủ sự kiện bảo mật, ghi sai cách, hoặc **có log nhưng không ai được cảnh báo**. Tên 2025 đổi từ "Monitoring" sang "**Alerting**" để nhấn mạnh: log chỉ có giá trị khi kích hoạt được hành động.

Các CWE tiêu biểu OWASP nêu: CWE-778 (log không đủ), CWE-532 (ghi dữ liệu nhạy cảm vào log), CWE-117 (không encode đầu ra khi ghi log, tức **log injection**: kẻ tấn công chèn ký tự xuống dòng để giả mạo dòng log).

| Nên ghi log | Không được ghi log |
|---|---|
| Đăng nhập thành công/thất bại, khóa tài khoản | Mật khẩu (kể cả mật khẩu sai) |
| Truy cập bị từ chối (401/403/404 bất thường hàng loạt) | Token phiên, cookie, API key |
| Lỗi validate đầu vào phía server | Số thẻ, dữ liệu cá nhân không cần thiết |
| Thao tác quản trị, thay đổi quyền | Nội dung body của API xác thực |
| Mỗi dòng có: thời gian, user/ID phiên đã băm, IP, `requestId`, hành động, kết quả | |

**Alerting** (cảnh báo): quy tắc biến log thành thông báo cho người trực. Ví dụ: "> 20 lần đăng nhập sai từ một IP trong 5 phút → gửi cảnh báo".

Một lỗi liên quan: **để lộ chính log/metrics ra ngoài**. Juice Shop có challenge *Exposed Metrics*: endpoint `/metrics` (định dạng Prometheus) mở công khai. Juice Shop xếp nó vào nhóm "Observability Failures" của riêng họ. Khóa học đề xuất xếp **A02** vì nguyên nhân gốc cần sửa là **cấu hình để lộ endpoint**. Lưu ý: trang A09:2025 của OWASP cũng liệt kê *"making logging and alerting events visible to a user or an attacker"* là một dấu hiệu A09 (và tham chiếu sang A01). Vì vậy A09 hoặc A01 cũng được chấp nhận nếu người học lập luận được; quan trọng là nêu đúng nguyên nhân gốc và cách sửa (chặn `/metrics` khỏi truy cập công khai).

### 2.3 A10:2025 Mishandling of Exceptional Conditions: xử lý sai tình huống bất thường

Đây là **hạng mục mới** của 2025 (24 CWE). OWASP mô tả: chương trình không **ngăn ngừa, phát hiện và phản ứng** đúng với tình huống bất thường, khó lường. Các CWE tiêu biểu:
- **CWE-209**: thông báo lỗi chứa thông tin nhạy cảm (stack trace, câu SQL, đường dẫn file, phiên bản).
- **CWE-636**: *Not Failing Securely ('Failing Open')*. Khi kiểm tra bảo mật gặp lỗi, hệ thống **cho phép** thay vì **từ chối**.
- **CWE-234**: không xử lý tham số bị thiếu.
- **CWE-476**: NULL pointer dereference (truy cập vào giá trị rỗng gây sập).

Hai khái niệm then chốt:
- **Fail-open vs fail-closed** (lỗi thì mở hay lỗi thì đóng): khi dịch vụ phân quyền timeout, *fail-open* cho qua (nguy hiểm), *fail-closed* từ chối và ghi log (an toàn).
- **Global error handler** (bộ xử lý lỗi tập trung): mọi ngoại lệ chưa bắt đều đi qua một chỗ. Chỗ này ghi chi tiết vào log nội bộ kèm `requestId`, còn người dùng chỉ nhận thông điệp chung kèm `requestId` để tra cứu. Trong todo-app: một error mapper duy nhất, lỗi 500 trả `INTERNAL_ERROR` với *"thông điệp chung"*.

Các tình huống bất thường QA nên chủ động tạo (trên hệ thống được phép): tham số thiếu, sai kiểu (`id=abc`), quá dài, ký tự đặc biệt, JSON hỏng, file sai định dạng, gọi sai thứ tự, dịch vụ phụ thuộc không phản hồi (môi trường test có hỗ trợ), hết phiên giữa chừng.

```mermaid
flowchart TD
  E[Ngoại lệ xảy ra] --> Q{Đang ở bước kiểm tra bảo mật?}
  Q -- Có --> FC[Fail-closed: từ chối + ghi log + cảnh báo nếu lặp lại]
  Q -- Không --> G[Global error handler]
  G --> L[Log nội bộ: stack, requestId, ngữ cảnh - không có mật khẩu/token]
  G --> R[Trả người dùng: mã lỗi chung + requestId, KHÔNG stack trace]
  G --> T[Rollback giao dịch dở dang, giải phóng tài nguyên]
```

## 3. Ví dụ thực hành

### 3.1 Fail-open và lộ stack trace: chạy cục bộ bằng Node.js

Lưu thành `error-demo.mjs`. Script chỉ lắng nghe `127.0.0.1:4000` và không cần cài gói.

```js
// error-demo.mjs — chạy: node error-demo.mjs  (chỉ lắng nghe 127.0.0.1:4000)
import http from 'node:http'
import { randomUUID } from 'node:crypto'

// Giả lập dịch vụ kiểm tra quyền bị sập (timeout, mất kết nối...)
function checkDiscountAllowed (userId) {
  throw new Error('ECONNREFUSED 10.0.0.5:6379 (policy-service)')
}

// SAI — fail-open: lỗi => coi như được phép
function canApplyDiscountFailOpen (userId) {
  try { return checkDiscountAllowed(userId) } catch { return true }
}

// ĐÚNG — fail-closed: lỗi => từ chối, ghi log nội bộ
function canApplyDiscountFailClosed (userId, requestId) {
  try { return checkDiscountAllowed(userId) } catch (err) {
    console.error(JSON.stringify({ level: 'error', requestId, event: 'policy_check_failed', msg: err.message }))
    return false
  }
}

http.createServer((req, res) => {
  const requestId = randomUUID()
  try {
    if (req.url === '/bad/discount') {
      return res.end(JSON.stringify({ discount: canApplyDiscountFailOpen('u1') }))
    }
    if (req.url === '/good/discount') {
      return res.end(JSON.stringify({ discount: canApplyDiscountFailClosed('u1', requestId) }))
    }
    if (req.url === '/bad/crash') {
      try { JSON.parse('{oops') } catch (err) {
        res.statusCode = 500
        return res.end(err.stack) // SAI: lộ stack trace cho người dùng
      }
    }
    if (req.url === '/good/crash') {
      try { JSON.parse('{oops') } catch (err) {
        console.error(JSON.stringify({ level: 'error', requestId, msg: err.message }))
        res.statusCode = 500
        res.setHeader('Content-Type', 'application/json')
        return res.end(JSON.stringify({ error: { code: 'INTERNAL_ERROR', message: 'Đã có lỗi xảy ra', requestId } }))
      }
    }
    res.statusCode = 404; res.end('Not found')
  } catch (err) {
    res.statusCode = 500; res.end('{"error":{"code":"INTERNAL_ERROR"}}')
  }
}).listen(4000, '127.0.0.1', () => console.log('http://127.0.0.1:4000'))
```

Mở terminal thứ hai:

```bash
for p in bad/discount good/discount bad/crash good/crash; do
  echo "== /$p"; curl -s -i http://127.0.0.1:4000/$p | sed -n '1p;$p'; echo
done
```

Kết quả đã chạy thử (Node.js v26.13.1, rút gọn: dòng trạng thái + dòng cuối của body):

```
== /bad/discount
HTTP/1.1 200 OK
{"discount":true}                        <- dịch vụ phân quyền sập mà vẫn được giảm giá (fail-open)
== /good/discount
HTTP/1.1 200 OK
{"discount":false}                       <- fail-closed
== /bad/crash
HTTP/1.1 500 Internal Server Error
    at HTTPParser.parserOnHeadersComplete (node:_http_common:125:17)   <- stack trace lộ ra ngoài
== /good/crash
HTTP/1.1 500 Internal Server Error
{"error":{"code":"INTERNAL_ERROR","message":"Đã có lỗi xảy ra","requestId":"5f84fb29-..."}}
```

Log phía server (terminal 1) vẫn đủ chi tiết để dev điều tra, nhờ `requestId` trùng với giá trị người dùng nhận:

```
{"level":"error","requestId":"c685e163-...","event":"policy_check_failed","msg":"ECONNREFUSED 10.0.0.5:6379 (policy-service)"}
{"level":"error","requestId":"5f84fb29-...","msg":"Expected property name or '}' in JSON at position 1 (line 1 column 2)"}
```

Bài học cho QA: khi kết quả là `500` thì chưa kết luận được gì. Phải xem **body có lộ gì không** và **hệ thống có cho qua thứ lẽ ra phải chặn không**.

### 3.2 Trang lỗi của Juice Shop: A02 (chính) + A10 (phụ) trên localhost

Với Juice Shop `v20.5.0` đang chạy local, xin một file không thuộc loại cho phép trong `/ftp`:

```bash
curl -s -i http://localhost:3000/ftp/eastere.gg | head -n 30
```

Kết quả mong đợi (theo mã nguồn `routes/fileServer.ts` và test e2e `publicFtp.spec.ts` của v20.5.0): `HTTP/1.1 403 Forbidden`, trang HTML có thông điệp `Only .md and .pdf files are allowed!` và **stack trace** chứa đường dẫn file trên server (`/juice-shop/build/routes/fileServer.js`...). Tiêu đề trang có dạng `OWASP Juice Shop (Express 4.x.x)`, tức là lộ cả **tên + phiên bản framework**. Đây là challenge **Error Handling** của LAB03.

Phân tích (chọn hạng mục chính theo **thứ cần sửa**, xem mục 5 điểm 7):
- **Hạng mục chính: A02.** `routes/fileServer.ts` đã chủ động từ chối file sai đuôi (403), tức code **có** lường trước tình huống. Thứ cần sửa là `server.ts` gọi `app.use(errorhandler())` (middleware dành cho môi trường dev) ở **mọi** môi trường, nên lỗi nào cũng bị render đầy đủ ra người dùng. Đó là cấu hình sai, đúng như OWASP A02:2025 Scenario #3 (*"configuration allows detailed error messages, such as stack traces"*). Juice Shop cũng xếp challenge này vào "Security Misconfiguration".
- **Hạng mục phụ: A10.** Hệ quả là thông báo lỗi chứa thông tin nhạy cảm, **CWE-209** (cùng CWE-550), nằm trong danh sách CWE của A10. Khi chấm bài, chấp nhận A10 là hạng mục chính nếu người học giải thích được.
- Phiên bản Express bị lộ giúp kẻ tấn công tra CVE (liên quan A03).

Ví dụ A10 "thuần" để so sánh: nhập `'` vào ô email ở form đăng nhập Juice Shop. Câu SQL ghép chuỗi ném ngoại lệ mà route không bắt, kết quả là 500 kèm `SQLITE_ERROR` (LAB02). Ở đây code **không lường trước** tình huống bất thường (và gốc rễ sâu hơn là A05). Tương tự là route lỗi của `error-demo.mjs` ở mục 3.1: chính code bắt lỗi `JSON.parse` rồi trả nguyên `err.stack` cho người dùng, không có middleware hay cấu hình nào liên quan, nên A10 là hạng mục chính.

> Chưa chạy được trong môi trường soạn bài (không có Docker). Đã đối chiếu với mã nguồn tag `v20.5.0`: `server.ts` dòng `app.use(errorhandler())`, `errorhandler.title = ... (Express ${utils.version('express')})`.

### 3.3 Threat modeling 10 phút cho US-002 (Đăng nhập) của todo-app: làm trên giấy

Bước 1, vẽ luồng: `Trình duyệt → POST /api/auth/login → AuthModule → bảng users (argon2id) → tạo phiên sessions → Set-Cookie __Host-sid`.

Bước 2, áp STRIDE rồi so với AC đã có:

| STRIDE | Điều gì có thể sai? | AC / thiết kế hiện có | Còn thiếu gì? (câu hỏi cho BA/Dev) |
|---|---|---|---|
| S | Đoán mật khẩu hàng loạt | US-002-AC5 khóa 5 lần/15 phút; giới hạn 50 lần/15 phút/IP | Có cảnh báo cho người trực khi nhiều tài khoản bị khóa cùng lúc không? (A09) |
| S | Dò xem email nào đã đăng ký | US-002-AC3: thông báo, mã lỗi và thời gian phản hồi giống hệt | Đủ cho login. Còn trang đăng ký thì sao? (409 `EMAIL_ALREADY_USED` có lộ không? Đây là câu hỏi thiết kế) |
| T | Gửi thêm `role` khi đăng ký | US-001-AC8: trường thừa bị bỏ qua | Đủ |
| R | Người dùng chối "tôi không đăng nhập lúc đó" | Chưa thấy AC về log đăng nhập | Đề xuất AC: log đăng nhập thành công/thất bại kèm thời gian, IP, `requestId` |
| I | Lỗi 500 lộ câu SQL | Error mapper: 500 là thông điệp chung | Cần TC: gửi JSON hỏng tới `/api/auth/login` thì nhận 400, không có stack |
| D | Hàng loạt request làm nghẽn argon2 (vì hàm băm chậm có chủ đích) | Giới hạn theo IP | Câu hỏi cho `qa-performance`/`qa-security`, **không tự thử** |
| E | Đăng nhập xong vào được trang admin | MVP không có admin | Đủ |

Bước 3 và 4: các ô "Còn thiếu" trở thành **câu hỏi mở** (`open-questions.md`) hoặc **test case security** (L06). Đây là đóng góp bảo mật lớn nhất của QA ở giai đoạn yêu cầu.

### 3.4 Dòng log tốt và dòng log xấu

```
# XẤU: có mật khẩu, không có requestId, dễ bị chèn dòng giả (CWE-117) nếu email chứa "\n"
2026-12-05 10:00:01 login failed for user=a@x.com password=Secret123

# TỐT: JSON có cấu trúc, không có bí mật, có trường để cảnh báo
{"ts":"2026-12-05T10:00:01Z","level":"warn","event":"auth.login_failed","emailHash":"9f2c…","ip":"203.0.113.7","requestId":"5f84fb29-…","failCount":4}
```

Log dạng JSON có cấu trúc giúp tự động **escape** ký tự xuống dòng (chống log injection) và cho phép viết quy tắc cảnh báo theo `event`.

## 4. Phát hiện & phòng tránh

| Hạng mục | QA phát hiện (mức 101) | Dev / thiết kế phòng tránh |
|---|---|---|
| A06 | Threat modeling nhẹ (STRIDE) trên user story; viết **abuse case** (kịch bản lạm dụng: "Là kẻ gian, tôi muốn…"); kiểm thử giá trị biên âm/0/rất lớn; gọi API bỏ qua bước UI; kiểm tra mọi ràng buộc ở UI cũng có ở server | Threat modeling ở giai đoạn thiết kế; đưa AC bảo mật vào story (giới hạn tần suất, kiểm tra trạng thái); validate nghiệp vụ ở server; dùng design pattern an toàn đã chuẩn hóa (ví dụ `TaskRepository.forRequest` của todo-app ép mọi truy vấn theo chủ sở hữu) |
| A09 | Sau khi chạy TC đăng nhập sai/403, **hỏi xem log** (qua dev/`qa-security`) có ghi sự kiện không; kiểm tra log không chứa mật khẩu/token; xác nhận có quy tắc cảnh báo cho sự kiện quan trọng; kiểm tra endpoint log/metrics không public | Danh sách sự kiện bắt buộc ghi log; log JSON có cấu trúc; `redact` trường nhạy cảm; tập trung log (SIEM); quy tắc cảnh báo + người trực; bảo vệ `/metrics` bằng mạng nội bộ/xác thực; lưu log đủ lâu cho điều tra |
| A10 | Gửi đầu vào bất thường (thiếu tham số, sai kiểu, JSON hỏng, file sai đuôi) **trên hệ thống được phép**; kiểm tra body lỗi không có stack trace/SQL/đường dẫn/phiên bản; với tính năng có bước kiểm tra quyền phụ thuộc dịch vụ khác, hỏi "nếu dịch vụ đó sập thì sao?" và yêu cầu TC fail-closed | Global error handler; thông điệp lỗi chung + `requestId`; nguyên tắc **fail-closed** cho mọi kiểm soát bảo mật; validate tham số thiếu/sai kiểu sớm; giao dịch có rollback; giải phóng tài nguyên trong `finally`; tắt middleware dev (`errorhandler`) ở production |

## 5. Lỗi thường gặp

1. **"Code đúng spec nên không có lỗi bảo mật."** Spec có thể thiếu kiểm soát (A06). QA cần đọc spec với tư duy "kẻ lạm dụng".
2. **Thấy 500 là báo bug "server lỗi" chung chung.** Hãy ghi rõ: body có lộ gì (A10) hay không, hành động có bị thực hiện dở dang không, có bị fail-open không. Ba trường hợp này có mức độ khác nhau rất nhiều.
3. **Chỉ test ở UI.** Nút bị disable ở UI không có nghĩa là API chặn. Logic nghiệp vụ phải được kiểm ở server (ở khóa 101 dùng DevTools/curl trên Juice Shop để thấy điều này).
4. **Đòi "log mọi thứ".** Log cả mật khẩu và token là một lỗ hổng mới (CWE-532). Log đúng sự kiện, không log bí mật.
5. **Có log là đủ.** Không có cảnh báo và người xem thì log chỉ có ích sau khi sự cố đã xảy ra. Đó là lý do 2025 đổi tên thành "Alerting".
6. **Thử "D" trong STRIDE bằng cách bắn tải vào hệ thống.** Ở khóa này, DoS chỉ được **xem xét trên thiết kế** (có giới hạn chưa?). Kiểm thử tải là việc của `qa-performance` trên môi trường riêng; kiểm thử rate-limit là việc của `qa-security` khi có scope.
7. **Gán mọi thông báo lỗi lộ thông tin vào A02.** Nếu nguyên nhân là code không xử lý tình huống bất thường thì đó là A10 (CWE-209). Nếu là bật nhầm chế độ debug/middleware dev thì đó là A02. Bug report nên ghi cả hai và chọn hạng mục chính theo thứ cần sửa. Ví dụ: trang lỗi `/ftp/eastere.gg` của Juice Shop → A02 chính (bật `errorhandler` ở mọi môi trường), A10 phụ; lỗi 500 khi nhập `'` vào form đăng nhập → A10 (ngoại lệ không được xử lý), gốc rễ A05.

## 6. Tóm tắt

- **A06 Insecure Design**: thiếu kiểm soát ngay từ thiết kế, code đúng cũng không cứu được. Công cụ của QA: STRIDE rút gọn, abuse case, câu hỏi "nếu làm ngược thì sao?".
- **A09 Logging & Alerting**: ghi đúng sự kiện, không ghi bí mật, có cảnh báo và có người phản ứng.
- **A10 Exceptional Conditions**: lỗi phải **fail-closed**, trả thông điệp chung, ghi chi tiết vào log nội bộ kèm `requestId`.
- QA tìm được ba loại lỗi này tốt hơn scanner vì QA hiểu nghiệp vụ và chủ động tạo tình huống bất thường.

## 7. Tự kiểm tra nhanh

1. Phân biệt insecure design và insecure implementation bằng một ví dụ từ US-002.
2. Dịch vụ kiểm tra mã khuyến mãi timeout và hệ thống vẫn áp dụng mã. Đây là hạng mục nào, CWE nào? Viết một dòng kết quả mong đợi cho test case.
3. Kể 3 sự kiện phải log và 2 thứ không được log cho tính năng đăng nhập.
4. Juice Shop mở `/metrics` công khai. Theo OWASP 2025, hạng mục chính là gì? Vì sao không phải A09?
5. Áp chữ "T" và "R" của STRIDE cho tính năng "xóa công việc" (US-007) của todo-app: mỗi chữ viết một câu hỏi.

<details><summary>Đáp án gợi ý</summary>

1. Design: spec không có khóa tạm khi đăng nhập sai liên tục, nên không có cơ chế nào chặn brute force. Implementation: spec có AC5 nhưng code đếm sai và không bao giờ khóa.
2. A10, CWE-636 (Failing Open). Kết quả mong đợi: "Khi dịch vụ khuyến mãi không phản hồi, đơn hàng **không** được áp mã, người dùng nhận thông báo thử lại, log có sự kiện `promo_check_failed`."
3. Nên log: đăng nhập thành công, đăng nhập thất bại, tài khoản bị khóa (mỗi dòng có IP, thời gian, `requestId`). Không log: mật khẩu, cookie/token phiên.
4. Đề xuất A02: nguyên nhân gốc cần sửa là cấu hình để lộ endpoint nội bộ. A09 không sai hoàn toàn (OWASP A09:2025 có nêu việc để dữ liệu log/cảnh báo hiển thị cho kẻ tấn công, kèm tham chiếu A01), nhưng trọng tâm của A09 là thiếu log/cảnh báo; khi viết bug, chọn hạng mục theo thứ cần sửa và ghi hạng mục còn lại là liên quan.
5. T: "A có xóa được việc của B bằng cách đổi ID trong request không?" R: "Nếu B nói việc của mình tự biến mất, có log ai đã xóa và lúc nào không?"
</details>

## Tham khảo

- OWASP Top 10:2025 A06 Insecure Design: https://owasp.org/Top10/2025/A06_2025-Insecure_Design/
- OWASP Top 10:2025 A09 Security Logging and Alerting Failures: https://owasp.org/Top10/2025/A09_2025-Security_Logging_and_Alerting_Failures/
- OWASP Top 10:2025 A10 Mishandling of Exceptional Conditions: https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/
- OWASP Cheat Sheet Series: Threat Modeling: https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html
- OWASP Cheat Sheet Series: Logging: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
- OWASP Cheat Sheet Series: Error Handling: https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html
- Threat Modeling Manifesto (4 câu hỏi): https://www.threatmodelingmanifesto.org/
- Microsoft: STRIDE threat categories (Threat Modeling Tool): https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats
- MITRE CWE-209, CWE-636, CWE-532, CWE-117: https://cwe.mitre.org/
- OWASP Juice Shop v20.5.0, mã nguồn (`server.ts`, `routes/fileServer.ts`): https://github.com/juice-shop/juice-shop/tree/v20.5.0
- Dự án nội bộ: `projects/todo-app/01-requirements/stories/US-002-login.md` (AC3, AC5), `US-010-data-isolation.md` (AC11), `projects/todo-app/02-design/tech-design.md` (error mapper, log redact)

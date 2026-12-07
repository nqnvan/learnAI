# SEC-101-LAB03: Lời giải (dành cho giảng viên / tự đối chiếu sau khi làm)

> Chỉ mở sau khi đã thử hết các gợi ý. Áp dụng cho **OWASP Juice Shop v20.5.0** chạy tại `http://localhost:3000`.
> Nguồn đối chiếu: mã nguồn tag `v20.5.0` (`server.ts`, `routes/fileServer.ts`, `routes/currentUser.ts`, `routes/verify.ts`, `lib/insecurity.ts`) và test e2e (`test/cypress/e2e/publicFtp.spec.ts`, `metrics.spec.ts`, `privacyPolicy.spec.ts`, `passwordHashLeak.spec.ts`, `contact.spec.ts`, `directAccess.spec.ts`).
> ⚠️ Các lệnh dưới đây **chưa được chạy trực tiếp** trên máy soạn bài (không có Docker). Kết quả mong đợi được suy ra từ mã nguồn và test e2e của Juice Shop. `qa-security` nên chạy lại một lượt khi review SME.

## Phần 0: Kiểm tra phiên bản
```bash
curl -s http://localhost:3000/rest/admin/application-version
# {"version":"20.5.0"}
```

## Phần A: Confidential Document (★, key `directoryListingChallenge`)

**Bước tái hiện**
1. Menu (☰) → *About Us*. Liên kết *"Check out our boring terms of use…"* trỏ tới `http://localhost:3000/ftp/legal.md`.
2. Bỏ tên file → mở `http://localhost:3000/ftp`. Trang hiện **danh sách file** của thư mục (directory listing): `acquisitions.md`, `announcement_encrypted.md`, `coupons_2013.md.bak`, `eastere.gg`, `encrypt.pyc`, `incident-support.kdbx`, `legal.md`, `package.json.bak`, `package-lock.json.bak`, `suspicious_errors.yml`, `quarantine/`…
3. Mở `http://localhost:3000/ftp/acquisitions.md`. Đây là tài liệu nội bộ ghi "confidential" về kế hoạch mua lại, và challenge được giải.

**Bằng chứng mong đợi**
```bash
curl -s -i http://localhost:3000/ftp | head -n 5
# HTTP/1.1 200 OK
# ... Content-Type: text/html; charset=utf-8
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:3000/ftp/acquisitions.md
# 200
```

**Phân tích (LO-4)**
- Hạng mục: **A02:2025 Security Misconfiguration** (directory listing bật, file nhạy cảm nằm trong thư mục public). OWASP A02:2025 Scenario #2 mô tả đúng tình huống directory listing. CWE gợi ý: CWE-548 (Exposure of Information Through Directory Listing), CWE-538 (Insertion of Sensitive Information into Externally-Accessible File or Directory). Lưu ý: trong danh sách CWE chính thức, CWE-548/538 được OWASP 2025 map vào **A01** (A01 cũng khuyến nghị "Disable web server directory listing"), nên chấp nhận A01 là hạng mục liên quan hoặc thay thế nếu người học lập luận được.
- Nguyên nhân gốc: `server.ts` bật `serveIndex('ftp', …)` cho `/ftp`, đồng thời phục vụ công khai mọi file `.md`/`.pdf` trong thư mục. Tài liệu nội bộ bị đặt chung chỗ với file public.
- Fix: theo giải thích chính thức của coding challenge (`data/static/codefixes/directoryListingChallenge.info.yml`), cách triệt để là **bỏ hẳn thư mục `/ftp`** và chuyển nội dung public hợp lệ sang nơi phù hợp. Chỉ tắt listing là **chưa đủ**, vì vẫn tải được file nếu đoán đúng tên.
- Test case kiểm tra lại: `GET /ftp` → 404/403, không có danh sách file. `GET /ftp/acquisitions.md` → 404. Trang điều khoản sử dụng vẫn mở được từ *About Us* (chức năng hợp lệ).

## Phần B: Error Handling (★, key `errorHandlingChallenge`)

**Bước tái hiện**
1. Trong `http://localhost:3000/ftp`, bấm `eastere.gg`, hoặc mở trực tiếp `http://localhost:3000/ftp/eastere.gg`.
2. Kết quả: **403 Forbidden** với trang lỗi HTML do middleware `errorhandler` tạo ra, gồm:
   - Tiêu đề dạng `OWASP Juice Shop (Express 4.x.x)`, tức là **lộ framework và phiên bản**.
   - Thông điệp `Error: Only .md and .pdf files are allowed!`.
   - **Stack trace** có đường dẫn trong container (dạng `/juice-shop/build/routes/fileServer.js:…`) và tên các module của Express.
3. Challenge được giải. Điều kiện trong `routes/verify.ts`: có lỗi và mã trạng thái `200` hoặc `> 401`.

Các cách khác cũng giải được (bất kỳ lỗi không được xử lý gọn): `http://localhost:3000/ftp/a/b` (403 *"File names cannot contain forward slashes!"*), hoặc nhập `'` vào ô email đăng nhập (500 kèm lỗi SQLite. Cách này thường đã giải tự động ở LAB02).

**Bằng chứng mong đợi**
```bash
curl -s -i http://localhost:3000/ftp/eastere.gg | head -n 1
# HTTP/1.1 403 Forbidden
curl -s http://localhost:3000/ftp/eastere.gg | grep -o '<title>[^<]*</title>'
# <title>OWASP Juice Shop (Express 4.x.x)</title>   (x.x tùy bản express được cài)
```

**Câu trả lời bước 10**: đường dẫn file cho biết cấu trúc mã nguồn (giúp đoán thêm endpoint/file). Tên và phiên bản Express (và các module trong stack) giúp tra CVE của đúng phiên bản đó (A03). Thông điệp "Only .md and .pdf" tiết lộ **quy tắc lọc**, gợi ý cho kẻ tấn công thử vượt qua bộ lọc (Juice Shop có challenge 4 sao *Poison Null Byte* khai thác đúng điểm này; ngoài phạm vi SEC-101).

**Phân tích (LO-4)**
- Hạng mục chính: **A02:2025 Security Misconfiguration**. `fileServer.ts` đã chủ động từ chối file (403); thứ cần sửa là middleware dành cho dev (`errorhandler`) được bật ở mọi môi trường (OWASP A02:2025 Scenario #3; Juice Shop cũng xếp challenge vào "Security Misconfiguration"). Hạng mục phụ: **A10:2025 Mishandling of Exceptional Conditions** (CWE-209: thông báo lỗi chứa thông tin nhạy cảm). Chấp nhận A10 làm hạng mục chính nếu người học giải thích được. Quy tắc: hạng mục chính là hạng mục mô tả **thứ cần sửa** (L05 mục 3.2 và mục 5 điểm 7).
- Nguyên nhân gốc: `server.ts` dùng `app.use(errorhandler())` cho mọi môi trường. Middleware này render toàn bộ `err.stack` ra response.
- Fix: global error handler riêng, trả thông điệp chung + `requestId`, ghi stack vào log nội bộ. Chỉ bật `errorhandler` khi `NODE_ENV=development`. Không đưa phiên bản framework vào tiêu đề trang lỗi.
- Test case kiểm tra lại: `GET /ftp/eastere.gg` (và `GET /ftp/a/b`, JSON hỏng tới `/rest/user/login`) → body **không** chứa `at `, `/juice-shop/`, `Express`; có mã lỗi chung. Log server có `requestId` tương ứng.

## Phần C: Security header

Lệnh: `curl -s -I http://localhost:3000/`

Bảng mong đợi (theo `server.ts` v20.5.0: `helmet.noSniff()`, `helmet.frameguard()`, `cors()` mặc định, `Permissions-Policy`, `X-Recruiting`; tắt `x-powered-by`):

| Header | Có/Thiếu | Ghi chú |
|---|---|---|
| `Content-Security-Policy` | **Thiếu** | Không có lớp phòng thủ bổ sung chống XSS (liên hệ LAB02) |
| `Strict-Transport-Security` | Thiếu | Bình thường với `http://localhost`. Production chạy HTTPS thì phải có |
| `X-Content-Type-Options` | Có: `nosniff` | |
| `X-Frame-Options` | Có: `SAMEORIGIN` | Chống clickjacking |
| `Access-Control-Allow-Origin` | Có: `*` | **Đáng ngờ** |
| (thêm) `Permissions-Policy: payment=(self)`, `X-Recruiting: …` | Có | `X-Recruiting` là "easter egg" tuyển dụng của Juice Shop |
| (thêm) `X-Powered-By` | Không có | Đã tắt đúng cách. Phiên bản vẫn lộ qua trang lỗi ở Phần B |

Giải thích `Access-Control-Allow-Origin: *`: server cho phép **mọi** domain đọc response bằng JavaScript. Mã nguồn có chú thích *"Bludgeon solution for possible CORS problems: Allow everything!"*. Đây là cấu hình "cho tiện" điển hình của **A02**. Lưu ý: trình duyệt không gửi cookie kèm khi giá trị là `*`. Rủi ro thực tế phụ thuộc vào cách API xác thực (Juice Shop dùng header `Authorization` lấy từ localStorage). Người học chỉ cần nêu được vì sao cấu hình này đáng ngờ và vì sao nên dùng allow-list domain.

## Phần C2: A08: kiểm tra toàn vẹn bằng SRI (LO-1)

Output mong đợi (đã chạy thử bằng OpenSSL trên macOS ngày 2026-12-05; giá trị xác định, ai chạy cũng ra giống nhau nếu nội dung file giống hệt):
```
# 12a
sha384-3VTzb8WlgEmVEI58DWS7DNZBRjYzmLqcBZypc2MaAce3ge/E2kAfQ1m9W20wwdtp
# 12b
sha384-rb5tsIzER/CgnG95WjB3B0gxMe1J101/sLdmKVDyAwOcdE/thEZc9TOwH0e2252R
```

Đáp án 12c:
1. Hai giá trị khác hoàn toàn. Nếu trang khai báo `integrity` bằng giá trị 12a, trình duyệt tính hash của file tải về (12b), thấy không khớp nên **chặn, không chạy** script và báo lỗi ở Console.
2. Không có `integrity` thì trình duyệt chạy bất cứ thứ gì CDN trả về, kể cả đoạn gửi cookie ra ngoài. Đây là A08 vì lỗi nằm ở chỗ hệ thống **tin một tài nguyên nhận về mà không kiểm chứng toàn vẹn**. A03 là góc nhìn rộng hơn về chuỗi cung ứng (thành phần nào, phiên bản nào, có CVE hay gói độc hại không). Chấp nhận nếu người học ghi "liên quan A03".
3. Chấp nhận một trong: kiểm chữ ký gói (`npm audit signatures`); ghim image Docker theo digest và đối chiếu `docker images --digests`; mass assignment: gửi thêm trường lạ (`role`, `isAdmin`) vào body API **trên hệ thống được phép** và kiểm tra server bỏ qua (CWE-915, ví dụ todo-app US-001-AC8); không deserialize dữ liệu không tin cậy; bản cập nhật tự động phải được kiểm chữ ký.

Ghi chú cho giảng viên: trang chủ Juice Shop v20.5.0 (`frontend/src/index.html`) chỉ tải một tài nguyên từ domain ngoài là stylesheet Google Fonts, và thẻ này không có `integrity`. Nếu người học hỏi thêm, giải thích rằng SRI chỉ dùng được cho file có nội dung cố định; CSS của Google Fonts sinh động theo trình duyệt nên thường không gắn SRI được. Cách xử lý là tự host font. Không trừ điểm nếu người học không nhắc tới điểm này.

## Phần D: tùy chọn

### D1 Exposed Metrics (★, key `exposedMetricsChallenge`)
- Bước: mở `http://localhost:3000/metrics` (đường dẫn mặc định của Prometheus). Trang text định dạng Prometheus với các chỉ số như `file_uploads_count`, `http_requests_count`, `juiceshop_version_info`, `juiceshop_challenges_solved`, `juiceshop_users_registered`, `juiceshop_wallet_balance_total`… (tiền tố `juiceshop` lấy từ tên ứng dụng; theo `routes/metrics.ts` v20.5.0). Như vậy là lộ cả số liệu kinh doanh (số người dùng, tổng số dư ví)
- Hạng mục: **A02** (endpoint giám sát nội bộ mở công khai). Juice Shop xếp vào nhóm "Observability Failures". A09 hoặc A01 cũng chấp nhận nếu người học lập luận được (trang A09:2025 nêu *"making logging and alerting events visible to a user or an attacker"* là dấu hiệu A09 và tham chiếu A01), miễn là nêu được nguyên nhân gốc là cấu hình để lộ endpoint.
- Fix: chỉ mở `/metrics` trên mạng nội bộ/port riêng, hoặc yêu cầu xác thực. Coding challenge `exposedMetricsChallenge_3_correct.ts` là tham khảo.
- TC: `GET /metrics` từ mạng ngoài → 401/403/404. Prometheus nội bộ vẫn scrape được.

### D2 Privacy Policy (★, key `privacyPolicyChallenge`)
- Bước: đăng nhập → Account → *Privacy & Security* → *Privacy Policy* (`http://localhost:3000/#/privacy-security/privacy-policy`).
- Không phải lỗ hổng. Challenge dạy thói quen **đọc chính sách trước khi kiểm thử**. Có thể so sánh với *Security Policy* (★★, đọc `/.well-known/security.txt`, RFC 9116), có liên hệ với L06 về ranh giới ủy quyền.

### D3 Password Hash Leak (★★, key `passwordHashLeakChallenge`)
- Bước:
  1. Đăng nhập bằng tài khoản **của chính bạn**.
  2. DevTools → Network: thấy request `GET /rest/user/whoami` trả `{"user":{"id":…,"email":…,"lastLoginIp":…,"profileImage":…}}`.
  3. Mở `http://localhost:3000/rest/user/whoami?fields=id,email,password` trong cùng tab trình duyệt (cookie `token` được gửi kèm). Phản hồi có `"password":"<32 ký tự hex>"`, và challenge được giải.
- Hạng mục: **A01:2025** (API trả thừa dữ liệu. Tham số `fields` cho phép client chọn bất kỳ thuộc tính nào của đối tượng user, tương ứng OWASP API Security "Excessive Data Exposure"). Đi kèm **A04** vì hash là MD5 không salt.
- Nguyên nhân gốc: `routes/currentUser.ts` lặp qua `fields` do client gửi và trả mọi trường có trong `user.data`, **không có allow-list**.
- Fix: allow-list trường được phép trả (`id`, `email`, `lastLoginIp`, `profileImage`). Không bao giờ đưa `password` vào đối tượng trả về. Đổi thuật toán băm (xem D4).
- TC: `GET /rest/user/whoami?fields=password,totpSecret` → không có trường `password`/`totpSecret`. `GET /rest/user/whoami` (không tham số) → vẫn trả đủ 4 trường hợp lệ.

### D4 Weird Crypto (★★, key `weirdCryptoChallenge`)
- Bước: hash ở D3 dài 32 ký tự hex (128 bit), đúng với **MD5** (`lib/insecurity.ts`: `crypto.createHash('md5')`). Mở `http://localhost:3000/#/contact`, Comment ghi ví dụ `Do not use md5 for password hashing - it is fast and unsalted`, chọn số sao, giải captcha, Submit. Challenge được giải.
- Đáp án được chấp nhận (`routes/verify.ts`, hàm `weirdCryptos`): comment chứa một trong `z85`, `base85`, `hashids`, `md5`, `base64`.
- Hạng mục: **A04:2025 Cryptographic Failures** (CWE-327/CWE-328/CWE-916: dùng hàm băm yếu, không đủ chi phí tính toán cho mật khẩu).
- Fix: băm mật khẩu bằng Argon2id/scrypt/yescrypt/PBKDF2 có salt. Chuyển đổi dần bằng cách băm lại khi người dùng đăng nhập thành công lần tới (L04 mục 3.2).
- TC: đăng ký hai tài khoản cùng mật khẩu → giá trị lưu trữ khác nhau và có định dạng của thuật toán mạnh (ví dụ tiền tố `$argon2id$`). Kiểm tra cần dev/`qa-security` hỗ trợ đọc CSDL test.
- Lưu ý sư phạm: challenge này mô phỏng việc **báo cáo lỗ hổng qua kênh chính thức** (feedback form), khớp với nội dung L06.

### D5 Misplaced IaC Files (★★, key `misplacedIacFiles`)
- Bước: mở `http://localhost:3000/infrastructure` (directory listing hiện `Dockerfile`, `docker-compose.yml`, `terraform/`), rồi mở `http://localhost:3000/infrastructure/Dockerfile`. Challenge được giải (điều kiện: URL kết thúc bằng `.tf`, `Dockerfile` hoặc `docker-compose.yml`).
- Hạng mục: **A02** (file không thuộc ứng dụng được đóng gói và phục vụ công khai). Ảnh hưởng **A03/A08**, vì lộ cấu hình build/hạ tầng giúp kẻ tấn công nhắm vào pipeline và hạ tầng.
- Fix: loại thư mục IaC khỏi artifact (`.dockerignore`, build chỉ copy thư mục cần thiết), bỏ route `/infrastructure`, quét artifact trước khi phát hành để tìm file thừa.
- TC: `GET /infrastructure` và `GET /infrastructure/Dockerfile` → 404. Image phát hành không chứa thư mục `infrastructure/` (kiểm bằng danh sách file trong image).
- ⚠️ Không yêu cầu và không khuyến khích dùng nội dung trong các file IaC để tấn công tiếp. Các challenge 3+ sao liên quan nằm ngoài phạm vi SEC-101.

## Phần E: bảng mẫu (đáp án tham chiếu)

| Challenge | Hạng mục OWASP 2025 (+ CWE) | Nguyên nhân gốc | Fix | TC kiểm tra lại |
|---|---|---|---|---|
| Confidential Document | A02 (liên quan A01; CWE-548, CWE-538 thuộc danh sách CWE của A01:2025) | Bật directory listing cho `/ftp`; tài liệu nội bộ để trong thư mục public | Bỏ `/ftp`, chuyển file public hợp lệ sang nơi phù hợp, không đặt tài liệu nội bộ trong web root | `GET /ftp` và `/ftp/acquisitions.md` → 404; link điều khoản ở About Us vẫn hoạt động |
| Error Handling | A02 (Scenario #3); phụ: A10 (CWE-209) | `errorhandler` (dành cho dev) render stack trace ở mọi môi trường | Global error handler trả thông điệp chung + `requestId`; tắt `errorhandler` ngoài dev | Các request gây lỗi → body không chứa stack/đường dẫn/phiên bản; log có `requestId` |
| Exposed Metrics | A02 | `/metrics` mở công khai | Giới hạn mạng/xác thực cho `/metrics` | `GET /metrics` từ ngoài → 401/403/404 |
| Password Hash Leak | A01 (+A04) | Tham số `fields` không có allow-list | Allow-list trường trả về | `?fields=password` → không có `password`; không tham số → đủ 4 trường |
| Weird Crypto | A04 (CWE-916/328) | Mật khẩu băm MD5 không salt | Argon2id/scrypt có salt, băm lại khi đăng nhập | Cùng mật khẩu → hash khác nhau, định dạng thuật toán mạnh |
| Misplaced IaC Files | A02 (ảnh hưởng A03/A08) | Thư mục IaC nằm trong artifact và được phục vụ | Loại khỏi artifact, bỏ route | `GET /infrastructure/Dockerfile` → 404 |

## Chấm nhanh (gợi ý cho giảng viên)
| Tiêu chí | Đạt khi |
|---|---|
| Môi trường | Có output `{"version":"20.5.0"}`; lệnh chạy có `127.0.0.1:` |
| Challenge bắt buộc | Có bằng chứng giải *Confidential Document* và *Error Handling* |
| Phần C2 (LO-1, A08) | Có 2 giá trị SRI khác nhau; câu 1 nêu trình duyệt chặn script; câu 2 nêu "tin mà không kiểm chứng toàn vẹn"; câu 3 có 1 điểm kiểm tra A08 hợp lệ |
| Bước tái hiện (LO-3) | Người khác làm lại được chỉ bằng cách đọc bài nộp |
| Phân tích (LO-4) | Mỗi challenge có hạng mục hợp lý + nguyên nhân gốc + ≥ 1 fix gốc (không chỉ vá triệu chứng) + 1 TC |
| Ranh giới | Không có dấu hiệu thao tác ngoài localhost; không có token/cookie thật trong bài nộp |

Lỗi hay gặp khi chấm: ghi fix "tắt directory listing" cho *Confidential Document* (chưa đủ, chỉ cho điểm một phần). Ghi A09 cho *Error Handling* (sai: A09 là thiếu log/cảnh báo, không phải lộ lỗi). Đề xuất fix "ẩn link About Us" (vá triệu chứng).

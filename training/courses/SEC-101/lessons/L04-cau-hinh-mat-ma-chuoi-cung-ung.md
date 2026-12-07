# SEC-101-L04: Cấu hình, mật mã & chuỗi cung ứng

**LO kiểm tra:** LO-1, LO-2, LO-3, LO-4 · **Thời lượng:** 45 phút · **Tiên quyết:** L01 (tổng quan, ranh giới ủy quyền), L02, L03

**Hạng mục OWASP Top 10:2025:** A02 Security Misconfiguration · A03 Software Supply Chain Failures · A04 Cryptographic Failures · A08 Software or Data Integrity Failures

> ⚠️ Ranh giới: mọi thao tác "thử" trong bài chỉ làm trên OWASP Juice Shop chạy ở `http://localhost:3000` của chính bạn (xem LAB01) hoặc trên file/script cục bộ trong máy bạn. Không gõ các đường dẫn/lệnh dưới đây vào website thật hay vào `projects/todo-app` — dự án đó chưa có `04-qa/security/scope.md` được ký (test strategy ghi Security/Pentest **Blocked (Q-06)**).

---

## 1. Tại sao cần biết?

Ở L02–L03, lỗ hổng nằm trong **logic code** (thiếu kiểm tra quyền, nối chuỗi SQL). Bài này nói về nhóm lỗi mà code nghiệp vụ có thể đúng hoàn toàn, nhưng ứng dụng vẫn bị xâm nhập vì:

- **Cấu hình sai**: một thư mục bị bật duyệt file (directory listing), trang lỗi in ra stack trace, tài khoản mặc định chưa đổi.
- **Dùng mật mã sai**: mật khẩu lưu bằng MD5, dữ liệu nhạy cảm truyền qua HTTP thường.
- **Tin nhầm thứ mình không viết ra**: thư viện bên thứ ba có lỗ hổng đã công bố, gói npm giả mạo tên, bản build/bản cập nhật không được kiểm tra tính toàn vẹn.

Theo dữ liệu OWASP Top 10:2025, **A02 Security Misconfiguration** đã leo từ hạng 5 (2021) lên hạng 2, và **A03 Software Supply Chain Failures** là hạng mục được cộng đồng khảo sát xếp hạng 1 nhiều nhất (50% người trả lời). Đây là những thứ QA có thể phát hiện sớm mà **không cần kỹ thuật tấn công phức tạp** — chỉ cần biết nhìn vào đâu.

Ví dụ ngay trong văn phòng — `projects/todo-app`:
- Brief, tiêu chí thành công 4: *"Mật khẩu được lưu dạng băm (hash) an toàn, không bao giờ lưu/ghi log dạng rõ."* → đây là yêu cầu thuộc **A04**.
- Tech design chọn `argon2id` có salt, đặt header `Content-Security-Policy`, `X-Content-Type-Options`, và quy định lỗi 500 *"không bao giờ chứa stack trace, câu SQL, tên bảng"* → đây là phòng ngừa **A02**.
- Test strategy yêu cầu *"dependency scan không còn CVE Critical/High có thể khai thác mà chưa xử lý"* → **A03**.

Nếu QA không hiểu các hạng mục này, những dòng trên chỉ là chữ; QA sẽ không biết viết test case nào để chứng minh chúng đúng.

## 2. Khái niệm cốt lõi

### 2.1 A02:2025 Security Misconfiguration — cấu hình bảo mật sai

**Định nghĩa:** ứng dụng, máy chủ, framework hoặc dịch vụ cloud được cài đặt/cấu hình ở trạng thái không an toàn. Lỗi không nằm ở "dòng code nghiệp vụ" mà ở **cách hệ thống được dựng lên**.

Dấu hiệu điển hình (theo trang A02:2025 của OWASP):

| Dấu hiệu | Ví dụ cụ thể |
|---|---|
| Tính năng thừa được bật | **Directory listing** (liệt kê thư mục — trình duyệt hiện danh sách file như Windows Explorer); trang quản trị/debug còn mở |
| Tài khoản/mật khẩu mặc định | `admin/admin` của bảng điều khiển chưa đổi |
| Thông báo lỗi quá chi tiết | Trả về **stack trace** (dấu vết ngăn xếp — danh sách hàm/file/số dòng nơi lỗi xảy ra), câu SQL, phiên bản framework |
| Thiếu **security header** (header HTTP bảo vệ trình duyệt) | Không có `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options` |
| Cloud storage để public | Bucket S3 cho phép đọc công khai |
| File không nên có trong bản phát hành | File `.bak`, thư mục `.git`, file IaC (**Infrastructure as Code** — file mô tả hạ tầng như Terraform, Dockerfile) |

Nguyên nhân gốc: không có **cấu hình chuẩn đã được làm cứng** (hardening baseline) áp dụng tự động cho mọi môi trường; ai cũng có thể bật tính năng "cho tiện" rồi quên tắt.

> Lưu ý chồng lấn: thông báo lỗi lộ thông tin được OWASP 2025 nêu ở cả A02 (trong phần mô tả và Scenario #3: *"configuration allows detailed error messages, such as stack traces"*) và A10 (danh sách CWE của A10 chứa CWE-209, CWE-550 — CWE-209 không nằm trong danh sách CWE của A02). L05 sẽ phân biệt kỹ. Quy tắc nhanh: **lỗi do bật/tắt sai cấu hình** → A02; **lỗi do code không lường trước tình huống bất thường** → A10. Ví dụ: trang lỗi có stack trace của Juice Shop (challenge *Error Handling*, LAB03) xếp **A02 chính, A10 phụ**, vì thứ cần sửa là middleware dành cho dev bị bật ở mọi môi trường.

### 2.2 A04:2025 Cryptographic Failures — lỗi mật mã

**Định nghĩa:** dữ liệu nhạy cảm không được bảo vệ đúng bằng mật mã, khi **truyền đi** (in transit) hoặc khi **lưu trữ** (at rest).

Ba khái niệm người mới hay nhầm:

| Khái niệm | Mục đích | Đảo ngược được? | Ví dụ |
|---|---|---|---|
| **Encoding** (mã hóa định dạng) | Đổi dạng biểu diễn để truyền/hiển thị | Có, **không cần khóa** — ai cũng giải được | Base64: `admin123` → `YWRtaW4xMjM=` |
| **Encryption** (mã hóa bảo mật) | Giữ bí mật, chỉ người có khóa đọc được | Có, **cần khóa** | AES-GCM, TLS |
| **Hashing** (băm) | Tạo "dấu vân tay" một chiều | **Không** (về nguyên tắc) | SHA-256, Argon2id |

**Băm mật khẩu** là trường hợp đặc biệt: hàm băm nhanh như MD5/SHA-1/SHA-256 là **sai** cho mật khẩu, vì kẻ tấn công lấy được CSDL có thể thử hàng tỷ mật khẩu mỗi giây. OWASP A04:2025 khuyến nghị: *"Store passwords using strong adaptive and salted hashing functions with a work factor… such as Argon2, yescrypt, scrypt or PBKDF2-HMAC-SHA-512"* (bcrypt cho hệ thống cũ).
- **Salt** (muối): chuỗi ngẫu nhiên riêng cho từng người dùng, trộn vào trước khi băm → hai người cùng mật khẩu vẫn có hash khác nhau.
- **Work factor** (hệ số chi phí): cố ý làm hàm băm chậm để đoán thử trở nên đắt.

Các lỗi A04 khác: truyền dữ liệu qua HTTP không TLS; thiếu HSTS; khóa/secret viết cứng trong code (hard-coded); dùng thuật toán lỗi thời (MD5, SHA-1, DES, RC4); tạo token bằng hàm ngẫu nhiên không an toàn (`Math.random()`).

### 2.3 A03:2025 Software Supply Chain Failures — lỗi chuỗi cung ứng phần mềm

**Định nghĩa:** rủi ro đến từ mọi thứ tham gia tạo ra phần mềm mà đội không trực tiếp viết hoặc không kiểm soát: thư viện (kể cả thư viện "bắc cầu" — **transitive dependency**, tức thư viện của thư viện), công cụ build, pipeline CI/CD, registry gói, image Docker nền.

OWASP ghi rõ hạng mục này mở rộng từ "Vulnerable and Outdated Components" (A06:2021): không chỉ "thư viện có CVE" mà còn **thư viện không còn được bảo trì** (CWE-1104), **thành phần không cập nhật được** (CWE-1329), pipeline bị xâm nhập, gói giả mạo.

Thuật ngữ:
- **CVE** (Common Vulnerabilities and Exposures): mã định danh công khai cho một lỗ hổng đã biết, ví dụ `CVE-2021-44228` (Log4Shell).
- **Advisory** (thông báo bảo mật): bản mô tả lỗ hổng + phiên bản bị ảnh hưởng + phiên bản đã sửa, ví dụ `GHSA-...` trên GitHub.
- **SBOM** (Software Bill of Materials — "danh sách nguyên liệu" của phần mềm): file liệt kê mọi thành phần + phiên bản trong sản phẩm. Hai định dạng phổ biến: **CycloneDX** (OWASP) và **SPDX** (Linux Foundation). Có SBOM thì khi một CVE mới công bố, đội trả lời được ngay "mình có bị ảnh hưởng không?".
- **Lockfile** (`package-lock.json`, `yarn.lock`…): ghim chính xác phiên bản + hash của từng gói, để mọi lần build cài cùng một thứ.
- **Typosquatting**: gói độc hại đặt tên gần giống gói thật (`expresss`, `lodahs`) chờ người gõ nhầm.

### 2.4 A08:2025 Software or Data Integrity Failures — lỗi toàn vẹn phần mềm hoặc dữ liệu

**Định nghĩa:** hệ thống **tin** vào code hoặc dữ liệu mà **không kiểm chứng tính toàn vẹn** (integrity — "không bị sửa đổi trên đường đi"). OWASP mô tả A08 là "ở mức thấp hơn" A03: A03 nhìn cả chuỗi cung ứng, A08 nhìn vào từng điểm "nhận một thứ rồi tin luôn".

Ví dụ:
- Ứng dụng tự cập nhật bằng cách tải file về rồi chạy, không kiểm tra chữ ký số.
- Trang web nhúng `<script src="https://cdn.../lib.js">` từ CDN bên ngoài mà không có **SRI** (Subresource Integrity — thuộc tính `integrity="sha384-..."` để trình duyệt từ chối file bị sửa).
- **Insecure deserialization** (giải tuần tự hóa không an toàn — CWE-502): nhận một object đã serialize từ client và dựng lại nó trên server.
- **Mass assignment** (gán hàng loạt — CWE-915): API nhận nguyên body JSON và ghi thẳng vào đối tượng, nên người dùng gửi thêm `"role":"admin"` là thành admin.

Ví dụ phòng ngừa thật từ `projects/todo-app/02-design/tech-design.md`: *"Trường thừa (`role`, `id`) bị bỏ qua (US-001-AC8)"* và *"khóa ngoài allow-list bị xóa trước khi tới handler"* — đây chính là chặn mass assignment (CWE-915, A08).

### 2.5 Sơ đồ: bốn hạng mục nằm ở đâu?

```mermaid
flowchart LR
  subgraph SC["A03 Supply chain"]
    R[Registry npm / Docker Hub] --> B[Build CI/CD]
    L[Thư viện bên thứ ba] --> B
  end
  B -->|artifact, image| D[Triển khai]
  D --> S[Máy chủ + cấu hình<br/>A02 Misconfiguration]
  S --> DB[(CSDL: mật khẩu, dữ liệu nhạy cảm<br/>A04 Cryptographic)]
  U[Người dùng] -- "HTTPS (A04)" --> S
  B -. "kiểm tra hash/chữ ký? (A08)" .-> D
  CDN[Script từ CDN] -. "SRI? (A08)" .-> U
```

## 3. Ví dụ thực hành

### 3.1 Directory listing và file nhạy cảm lộ ra (A02) — trên Juice Shop local

Điều kiện: Juice Shop `v20.5.0` đang chạy theo LAB01 (`http://localhost:3000`).

```bash
# Xem header + 20 dòng đầu của trang /ftp
curl -s -i http://localhost:3000/ftp | head -n 20
```

Kết quả mong đợi: `HTTP/1.1 200 OK` và một trang HTML liệt kê file (`acquisitions.md`, `package.json.bak`, `coupons_2013.md.bak`…). Đó là **directory listing** đang bật. Trong mã nguồn Juice Shop v20.5.0 (`server.ts`), dòng gây lỗi là:

```ts
app.use('/ftp', serveIndexMiddleware, serveIndex('ftp', { icons: true }))
```

Đây là cấu hình (bật middleware `serve-index`), không phải logic nghiệp vụ → A02. Việc mở `acquisitions.md` là challenge **Confidential Document** của LAB03.

> Chưa chạy trong môi trường soạn bài (máy soạn không có Docker). Đường dẫn và dòng code đã đối chiếu với mã nguồn tag `v20.5.0` và test e2e `test/cypress/e2e/publicFtp.spec.ts` của chính Juice Shop.

### 3.2 Băm mật khẩu: MD5 vs scrypt (A04) — chạy cục bộ bằng Node.js

Juice Shop v20.5.0 băm mật khẩu bằng MD5 không salt (`lib/insecurity.ts`: `crypto.createHash('md5')`). Script dưới đây cho thấy vì sao như vậy là sai. Lưu thành `hash-demo.mjs`, chạy `node hash-demo.mjs` (Node.js ≥ 18, không cần cài thêm gói):

```js
import { createHash, scryptSync, randomBytes, timingSafeEqual } from 'node:crypto'

const password = 'admin123'

// SAI: MD5 không salt — nhanh, cùng mật khẩu => cùng hash
const md5 = (s) => createHash('md5').update(s).digest('hex')
console.log('MD5 user A :', md5(password))
console.log('MD5 user B :', md5(password))

// ĐÚNG HƠN: hàm băm chậm có salt (scrypt có sẵn trong Node.js)
function hashPassword (pw) {
  const salt = randomBytes(16)
  const key = scryptSync(pw, salt, 64, { N: 2 ** 14, r: 8, p: 1 })
  return `scrypt$${salt.toString('base64')}$${key.toString('base64')}`
}
function verifyPassword (pw, stored) {
  const [, saltB64, keyB64] = stored.split('$')
  const key = scryptSync(pw, Buffer.from(saltB64, 'base64'), 64, { N: 2 ** 14, r: 8, p: 1 })
  return timingSafeEqual(key, Buffer.from(keyB64, 'base64'))
}
const a = hashPassword(password)
const b = hashPassword(password)
console.log('scrypt A   :', a.slice(0, 40) + '...')
console.log('scrypt B   :', b.slice(0, 40) + '...')
console.log('A === B ?  :', a === b)
console.log('verify ok  :', verifyPassword('admin123', a))
console.log('verify sai :', verifyPassword('admin124', a))
```

Kết quả đã chạy thử (Node.js v26.13.1; phần salt/hash scrypt mỗi lần chạy sẽ khác):

```
MD5 user A : 0192023a7bbd73250516f069df18b500
MD5 user B : 0192023a7bbd73250516f069df18b500
scrypt A   : scrypt$4eBytS+f3TB4Qri/q33ncQ==$PTbYIDq5...
scrypt B   : scrypt$qn0YmaRuKs0xH93N7aMhiQ==$mwZQRek6...
A === B ?  : false
verify ok  : true
verify sai : false
```

Đọc kết quả:
- MD5 cho **cùng một chuỗi** với cùng mật khẩu → nhìn CSDL là biết hai người dùng chung mật khẩu; chuỗi `0192023a…` của mật khẩu phổ biến có sẵn trong các bảng tra cứu công khai.
- scrypt có salt ngẫu nhiên → hai hash khác nhau, vẫn kiểm tra đúng/sai được. Trong dự án thật dùng thư viện đã kiểm chứng (todo-app chọn `argon2id`), không tự chế.

Và encoding ≠ encryption (chạy trên macOS/Linux):

```bash
printf 'admin123' | base64          # YWRtaW4xMjM=
echo YWRtaW4xMjM= | base64 -d       # admin123  -> ai cũng giải được, không cần khóa
```

### 3.3 Quét thư viện có lỗ hổng và tạo SBOM (A03) — chạy cục bộ bằng npm

Tạo thư mục trống, file `package.json` cố ý dùng `lodash` bản cũ:

```json
{
  "name": "audit-demo",
  "version": "1.0.0",
  "private": true,
  "dependencies": { "lodash": "4.17.15" }
}
```

```bash
npm install --package-lock-only --ignore-scripts   # chỉ tạo lockfile, không chạy script cài đặt
npm audit                                          # đối chiếu với cơ sở dữ liệu advisory
npm sbom --sbom-format cyclonedx --package-lock-only > bom.json   # tạo SBOM CycloneDX
```

Kết quả đã chạy thử (npm 11.20.0, ngày 2026-12-05 — danh sách advisory sẽ thay đổi theo thời gian):

```
# npm audit report

lodash  <=4.17.23
Severity: high
Command Injection in lodash - https://github.com/advisories/GHSA-35jh-r3h4-6jhm
Prototype Pollution in lodash - https://github.com/advisories/GHSA-p6mc-m468-83gw
...
1 high severity vulnerability
```

`bom.json` chứa `"bomFormat": "CycloneDX"` và thành phần `pkg:npm/lodash@4.17.15` (định danh **purl** — package URL). Image Docker của Juice Shop v20.5.0 cũng tự tạo SBOM khi build (`npm run sbom` trong `Dockerfile`).

Vì sao QA cần quan tâm: `npm audit`/Dependabot/OWASP Dependency-Check thường chạy trong CI. QA không cần tự sửa thư viện, nhưng cần **đọc được** báo cáo: gói nào, mức độ, có bản sửa không, gói đó có thật sự được dùng trong runtime không — để xếp mức độ bug (L06).

> `--ignore-scripts` là thói quen tốt khi cài gói không rõ nguồn: script `postinstall` của gói độc hại là đường tấn công chuỗi cung ứng phổ biến.

### 3.4 Kiểm tra toàn vẹn (A08): chữ ký gói, digest image, SRI

```bash
# Trong thư mục audit-demo ở trên, sau khi cài thật:
npm ci --ignore-scripts
npm audit signatures
# -> "1 package has a verified registry signature"  (đã chạy thử, npm 11.20.0)
```

Ghim image Docker theo **digest** (mã băm nội dung) thay vì chỉ theo tag — tag có thể bị đẩy lại, digest thì không:

```bash
docker pull bkimminich/juice-shop@sha256:c9fee339f833aafdcd7da115c9b99409f2766de5e2882f0267838efafbfedd09
```

> Digest trên lấy từ Docker Hub API cho tag `v20.5.0` (ngày 2026-12-05). **Chưa chạy `docker pull` trong môi trường soạn bài** (không có Docker) — người học tự đối chiếu bằng `docker images --digests`.

Tạo giá trị SRI cho một file script (thử với file cục bộ):

```bash
printf 'console.log("hello")\n' > lib.js
echo "sha384-$(openssl dgst -sha384 -binary lib.js | openssl base64 -A)"
# sha384-3VTzb8WlgEmVEI58DWS7DNZBRjYzmLqcBZypc2MaAce3ge/E2kAfQ1m9W20wwdtp
```

```html
<script src="https://cdn.example.com/lib.js"
        integrity="sha384-3VTzb8WlgEmVEI58DWS7DNZBRjYzmLqcBZypc2MaAce3ge/E2kAfQ1m9W20wwdtp"
        crossorigin="anonymous"></script>
```

Nếu ai đó sửa `lib.js` trên CDN, hash không khớp → trình duyệt không chạy script.

## 4. Phát hiện & phòng tránh

| Hạng mục | QA phát hiện bằng cách nào (mức 101, chỉ trên hệ thống được phép) | Dev phòng tránh / khắc phục |
|---|---|---|
| A02 | Thử mở các đường dẫn hay bị lộ (`/ftp`, `/backup`, `/.git/`, `/metrics`, `/api-docs`) **trên Juice Shop local**; xem tab Network → Response Headers có đủ security header không; gây lỗi nhỏ (tham số sai kiểu) xem có stack trace không; đối chiếu cấu hình giữa dev/staging/prod | Tắt directory listing; xóa file thừa khỏi artifact (`.dockerignore`, build chỉ copy thư mục cần); error handler chung trả thông điệp tối giản; bật security header bằng middleware (ví dụ `helmet` cho Express); một **hardening baseline** áp dụng tự động (IaC) cho mọi môi trường; quét cấu hình định kỳ |
| A04 | Kiểm tra mọi trang dùng HTTPS + HSTS; xem response API có trả trường `password`/hash/token không cần thiết; xem cookie phiên có `Secure`, `HttpOnly`; hỏi dev thuật toán băm mật khẩu (yêu cầu ghi trong tech design) | Băm mật khẩu bằng Argon2id/scrypt/yescrypt/PBKDF2 (bcrypt cho hệ thống cũ) có salt + work factor; TLS 1.2+ ở mọi nơi; không hard-code secret — dùng secret manager; chỉ trả các trường cần thiết (allow-list output); dùng CSPRNG (`crypto.randomBytes`) cho token |
| A03 | Đọc báo cáo `npm audit`/Dependabot trong CI; hỏi "có SBOM chưa?"; xem trang lỗi/header có lộ phiên bản framework (để biết bản đó có CVE không) | Lockfile commit vào repo + `npm ci`; quét dependency tự động trong CI, chặn build khi có CVE Critical/High có bản sửa; tạo SBOM mỗi bản build; gỡ thư viện không dùng/không còn bảo trì; nguồn gói tin cậy (registry nội bộ/allow-list) |
| A08 | Kiểm tra script từ domain ngoài có `integrity`; thử gửi thêm trường lạ (`role`, `isAdmin`) vào body API **trên Juice Shop/hệ thống được phép** và xem có bị ghi nhận không | Kiểm chữ ký/hash cho mọi gói, bản cập nhật, image (digest, `npm audit signatures`, cosign); SRI cho tài nguyên CDN; allow-list trường đầu vào (chặn mass assignment); không deserialize dữ liệu không tin cậy; bảo vệ pipeline CI/CD (review bắt buộc, quyền tối thiểu) |

Test case gợi ý (sẽ dùng ở L06/LAB04):
- *"GET `/ftp` (hoặc thư mục tĩnh bất kỳ) → không trả danh sách file (403/404)."*
- *"Phản hồi API thông tin người dùng không chứa trường `password`, kể cả khi thêm tham số `fields=password`."*
- *"Pipeline CI fail khi `npm audit --audit-level=high` báo lỗ hổng có bản sửa."*

## 5. Lỗi thường gặp

1. **Nhầm Base64 là mã hóa.** Base64 là encoding, ai cũng giải ngược được. Thấy token/mật khẩu "trông ngẫu nhiên" trong request đừng vội cho là an toàn — thử giải Base64 trên máy bạn.
2. **"SHA-256 là đủ cho mật khẩu."** SHA-256 an toàn cho kiểm tra toàn vẹn file, nhưng **quá nhanh** cho mật khẩu. Mật khẩu cần hàm băm chậm có salt.
3. **Chỉ tắt directory listing là xong.** Tắt listing thì vẫn tải được file nếu đoán đúng tên (giải thích của chính Juice Shop cho coding challenge này). Phải bỏ file nhạy cảm ra khỏi thư mục public.
4. **Coi `npm audit` báo 0 lỗi là "chuỗi cung ứng an toàn".** `npm audit` chỉ thấy lỗ hổng **đã công bố**. Không phát hiện gói độc hại mới, pipeline bị xâm nhập, hay gói không còn bảo trì.
5. **Chạy `npm audit fix --force` tùy tiện.** Lệnh này có thể nâng cấp lên bản major gây vỡ tính năng. QA nên báo cáo, để dev quyết định và chạy regression.
6. **Gán sai hạng mục khi "lộ phiên bản".** Lộ phiên bản framework bản thân là A02 (cấu hình để lộ thông tin); việc phiên bản đó **có CVE** mới là A03. Một phát hiện có thể dính hai hạng mục — chọn hạng mục mô tả **nguyên nhân gốc** cần sửa.
7. **Thử các đường dẫn "hay bị lộ" trên site thật "chỉ để xem".** Đây đã là hành vi dò quét trái phép. Chỉ làm trên Juice Shop local hoặc hệ thống có `scope.md`.

## 6. Tóm tắt

- **A02 Misconfiguration**: hệ thống dựng sai — tính năng thừa, mặc định chưa đổi, lỗi quá chi tiết, thiếu header. Sửa bằng hardening baseline tự động.
- **A04 Cryptographic Failures**: bảo vệ dữ liệu nhạy cảm sai — HTTP thường, MD5 cho mật khẩu, secret trong code. Encoding ≠ encryption ≠ hashing.
- **A03 Supply Chain Failures**: rủi ro từ thứ mình không viết — thư viện có CVE/không bảo trì, gói giả mạo, pipeline. Công cụ: lockfile, quét dependency, SBOM.
- **A08 Integrity Failures**: tin code/dữ liệu mà không kiểm chứng — thiếu chữ ký/hash/SRI, deserialization, mass assignment.
- Mỗi hạng mục đều có cách QA kiểm tra mức 101 mà không cần công cụ tấn công: đọc response, header, báo cáo CI, tài liệu thiết kế.

## 7. Tự kiểm tra nhanh

1. Phân biệt encoding, encryption, hashing bằng một câu mỗi loại. Base64 thuộc loại nào?
2. Vì sao hai người dùng cùng mật khẩu `admin123` có cùng hash trong Juice Shop nhưng không cùng hash trong todo-app?
3. `npm audit` báo 0 lỗ hổng. Còn những rủi ro A03 nào nó không phát hiện được?
4. API đăng ký chấp nhận `{"email":"a@x.com","password":"...","role":"admin"}` và tài khoản mới thành admin. Hạng mục nào? Dev sửa thế nào?
5. Trang `/ftp` trả danh sách file. Dev đề xuất "tắt listing". Như vậy đã đủ chưa? Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Encoding đổi định dạng, không cần khóa (Base64). Encryption giữ bí mật, cần khóa để giải. Hashing là một chiều, dùng để so sánh/kiểm tra toàn vẹn.
2. Juice Shop dùng MD5 không có salt nên cùng đầu vào cho cùng đầu ra. todo-app dùng argon2id, mỗi người dùng có salt ngẫu nhiên riêng.
3. Gói độc hại mới hoặc typosquatting chưa có advisory; thư viện không còn bảo trì; pipeline/CI bị xâm nhập; image nền lỗi thời (nếu không quét image); thư viện được nhúng thủ công ngoài `package.json`.
4. A08 (mass assignment, CWE-915). Hệ quả là leo thang quyền, liên quan A01. Cách sửa: allow-list các trường được nhận, bỏ qua trường thừa, gán role ở server.
5. Chưa đủ, vì vẫn tải được file nếu đoán đúng tên. Phải chuyển file nhạy cảm ra khỏi thư mục public (hoặc bỏ hẳn route).
</details>

## Tham khảo

- OWASP Top 10:2025 — A02 Security Misconfiguration: https://owasp.org/Top10/2025/A02_2025-Security_Misconfiguration/
- OWASP Top 10:2025 — A03 Software Supply Chain Failures: https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/
- OWASP Top 10:2025 — A04 Cryptographic Failures: https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/
- OWASP Top 10:2025 — A08 Software or Data Integrity Failures: https://owasp.org/Top10/2025/A08_2025-Software_or_Data_Integrity_Failures/
- OWASP Cheat Sheet Series — Password Storage: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- OWASP Cheat Sheet Series — HTTP Headers: https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
- OWASP Cheat Sheet Series — Software Supply Chain Security: https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html
- OWASP CycloneDX (SBOM standard): https://cyclonedx.org/
- npm Docs — `npm audit`, `npm sbom` (npm v11): https://docs.npmjs.com/cli/v11/commands/npm-audit, https://docs.npmjs.com/cli/v11/commands/npm-sbom
- MDN — Subresource Integrity: https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity
- OWASP Juice Shop v20.5.0 — mã nguồn (`server.ts`, `lib/insecurity.ts`): https://github.com/juice-shop/juice-shop/tree/v20.5.0
- Dự án nội bộ: `projects/todo-app/00-brief.md` (tiêu chí 4), `projects/todo-app/02-design/tech-design.md` (băm argon2id, header bảo mật, allow-list trường), `projects/todo-app/04-qa/test-strategy.md` (dependency scan, Security Blocked Q-06)

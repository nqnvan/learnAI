# SEC-101-L01: Tổng quan OWASP Top 10:2025 — tư duy tester, đạo đức và ranh giới ủy quyền

**LO kiểm tra:** LO-1, LO-5 · **Thời lượng:** 45 phút · **Tiên quyết:** Không (chỉ cần hiểu HTTP request/response, cookie, DevTools — xem "Điều kiện tiên quyết" trong `syllabus.md`)

> Lab đi kèm: `labs/LAB01-dung-moi-truong-va-access-control.md` (phần Nhiệm vụ 1 — dựng Juice Shop local).

## 1. Tại sao cần biết?

Hãy nhìn vào dự án thật của văn phòng — `projects/todo-app`:

- Quy tắc nghiệp vụ **BR-G1** trong `01-requirements/prd.md`: *"Mọi thao tác đọc/ghi công việc đều phải kiểm tra `owner_id` = người dùng của phiên hiện tại ở tầng API/máy chủ."* Nếu Dev quên kiểm tra này ở một endpoint duy nhất, người dùng A đổi ID trên URL là đọc được công việc của B. Đây là lỗi **đứng số 1** trong OWASP Top 10 (Broken Access Control).
- Test case `TC-TASK-016` kiểm tra tiêu đề công việc chứa `<script>alert(1)</script>` phải hiển thị dạng chữ. Nếu không, đó là **XSS** — thuộc hạng mục Injection.
- Một số bước trong test case có nhãn `[SEC-Q06]` và bị **Blocked** vì dự án chưa có `04-qa/security/scope.md`. Lý do: kỹ thuật tấn công chỉ được dùng khi có ủy quyền bằng văn bản.

Là QA, bạn không cần trở thành pentester. Nhưng bạn cần:
1. **Nói cùng ngôn ngữ** với `qa-security`/`qa-pentest` và Dev — OWASP Top 10 chính là bộ từ vựng chung đó.
2. **Nhận ra rủi ro sớm** khi đọc user story/AC (rẻ hơn rất nhiều so với phát hiện sau release).
3. **Biết giới hạn của mình**: thử gì thì được, khi nào phải dừng lại và chuyển cho đội security.

Không biết những điều này, hậu quả thường gặp là: bỏ sót lỗi nghiêm trọng vì "chức năng vẫn chạy đúng", hoặc ngược lại — tự ý thử tấn công lên hệ thống không được phép (vi phạm pháp luật và hợp đồng, kể cả khi ý định tốt).

## 2. Khái niệm cốt lõi

### 2.1. OWASP là gì?
- **OWASP** (Open Worldwide Application Security Project — Dự án Bảo mật Ứng dụng Mở Toàn cầu) là tổ chức phi lợi nhuận, cộng đồng mở, phát hành miễn phí tài liệu và công cụ bảo mật ứng dụng.
- Các sản phẩm bạn sẽ gặp trong khóa và trong công việc:
  - **OWASP Top 10**: tài liệu *nâng cao nhận thức* (awareness document) liệt kê 10 nhóm rủi ro bảo mật ứng dụng web phổ biến/nghiêm trọng nhất. Đây **không phải** tiêu chuẩn kiểm thử đầy đủ.
  - **ASVS** (Application Security Verification Standard — tiêu chuẩn kiểm chứng bảo mật ứng dụng): danh sách yêu cầu chi tiết, dùng làm chuẩn để viết AC/test.
  - **WSTG** (Web Security Testing Guide): hướng dẫn kỹ thuật kiểm thử.
  - **Cheat Sheet Series**: hướng dẫn ngắn cho Dev cách phòng tránh từng loại lỗi.
  - **Juice Shop**: ứng dụng web **cố ý có lỗ hổng** để học — môi trường lab của khóa này.

### 2.2. OWASP Top 10:2025 — danh sách chính thức

Đã đối chiếu với trang chính thức https://owasp.org/Top10/2025/ ngày 2026-12-05 (khớp tên và thứ tự trong đề cương — liên quan Q-01).

| Mã | Hạng mục (giữ nguyên tên EN) | Giải thích ngắn (VI) | Ví dụ một câu |
|---|---|---|---|
| A01:2025 | Broken Access Control | Kiểm soát truy cập hỏng: người dùng làm được việc/xem được dữ liệu vượt quyền. Từ 2025 gộp cả **SSRF** (Server-Side Request Forgery — lừa máy chủ gửi request tới nơi kẻ tấn công chọn). | Đổi `/api/tasks/123` thành `/api/tasks/124` và xem được công việc của người khác. |
| A02:2025 | Security Misconfiguration | Cấu hình sai/không an toàn: mặc định, bật thừa tính năng, lộ thư mục, thông báo lỗi chi tiết. | Máy chủ cho liệt kê thư mục `/ftp` chứa tài liệu nội bộ. |
| A03:2025 | Software Supply Chain Failures | Lỗi chuỗi cung ứng phần mềm: thư viện lỗi thời/độc hại, build pipeline bị xâm nhập, không biết mình đang dùng gì. | Dùng một gói npm có lỗ hổng đã công bố từ 2 năm trước. |
| A04:2025 | Cryptographic Failures | Lỗi mật mã: không mã hóa dữ liệu nhạy cảm, thuật toán yếu, băm mật khẩu sai cách. | Lưu mật khẩu bằng MD5 không có salt. |
| A05:2025 | Injection | Chèn mã: dữ liệu người dùng bị hiểu thành lệnh (SQL, OS command, HTML/JS — tức **XSS**). | Ô email nhập `' OR 1=1--` và đăng nhập được không cần mật khẩu. |
| A06:2025 | Insecure Design | Thiết kế không an toàn: lỗ hổng nằm ở chính thiết kế/logic nghiệp vụ, code đúng thiết kế vẫn sai. | Mã giảm giá dùng được không giới hạn số lần vì thiết kế không có quy tắc đó. |
| A07:2025 | Authentication Failures | Lỗi xác thực: mật khẩu yếu, không chống brute force, quản lý phiên (session) sai. | Admin dùng mật khẩu `admin123`, đăng nhập sai bao nhiêu lần cũng không bị khóa. |
| A08:2025 | Software or Data Integrity Failures | Lỗi toàn vẹn phần mềm/dữ liệu: tin vào code/dữ liệu/bản cập nhật mà không kiểm chứng chữ ký hay nguồn gốc. | Ứng dụng tự cập nhật từ URL HTTP không kiểm tra chữ ký. |
| A09:2025 | Security Logging & Alerting Failures | Lỗi ghi log & cảnh báo bảo mật: không ghi lại hoặc không cảnh báo sự kiện đáng ngờ. | 10.000 lần đăng nhập sai trong một giờ mà không ai biết. |
| A10:2025 | Mishandling of Exceptional Conditions | Xử lý sai tình huống bất thường: lỗi không được xử lý, lộ stack trace, "fail-open" (gặp lỗi thì cho qua). | Dịch vụ kiểm tra quyền bị timeout → hệ thống mặc định cho phép truy cập. |

### 2.3. Đối chiếu 2025 ↔ 2021
Nhiều công cụ, báo cáo cũ và bài viết trên mạng vẫn dùng mã 2021. **Luôn ghi kèm năm** khi viết mã hạng mục (ví dụ `A05:2025`, không chỉ `A05`) — vì `A05:2021` là Security Misconfiguration còn `A05:2025` là Injection.

| 2025 | 2021 tương ứng | Thay đổi chính |
|---|---|---|
| A01 Broken Access Control | A01:2021 + A10:2021 SSRF | SSRF được gộp vào |
| A02 Security Misconfiguration | A05:2021 | Tăng hạng |
| A03 Software Supply Chain Failures | A06:2021 Vulnerable and Outdated Components | Mở rộng: không chỉ thư viện lỗi thời mà cả toàn bộ chuỗi build/phân phối |
| A04 Cryptographic Failures | A02:2021 | Giảm hạng |
| A05 Injection (gồm XSS) | A03:2021 | Giảm hạng |
| A06 Insecure Design | A04:2021 | Giảm hạng |
| A07 Authentication Failures | A07:2021 Identification and Authentication Failures | Đổi tên ngắn gọn |
| A08 Software or Data Integrity Failures | A08:2021 | Giữ nguyên |
| A09 Security Logging & Alerting Failures | A09:2021 Security Logging and Monitoring Failures | Nhấn mạnh *cảnh báo* (alerting) thay vì chỉ *giám sát* |
| A10 Mishandling of Exceptional Conditions | — (mới) | Hạng mục mới, một phần từ "poor error handling" trước đây |

```mermaid
flowchart LR
  subgraph Y2021[Top 10:2021]
    a1[A01 BAC]; a10[A10 SSRF]; a5[A05 Misconfig]; a6[A06 Outdated Components]
    a2[A02 Crypto]; a3[A03 Injection]; a4[A04 Insecure Design]
  end
  subgraph Y2025[Top 10:2025]
    b1[A01 BAC]; b2[A02 Misconfig]; b3[A03 Supply Chain]; b4[A04 Crypto]
    b5[A05 Injection]; b6[A06 Insecure Design]; b10[A10 Exceptional Conditions - mới]
  end
  a1 --> b1; a10 --> b1; a5 --> b2; a6 --> b3; a2 --> b4; a3 --> b5; a4 --> b6
```

### 2.4. Tư duy kẻ tấn công vs tư duy tester
| | Tester chức năng | Tư duy bảo mật (attacker mindset) |
|---|---|---|
| Câu hỏi | "Chức năng có làm đúng điều nó **phải** làm không?" | "Chức năng có làm điều nó **không được** làm không?" |
| Dữ liệu vào | Dữ liệu hợp lệ + vài trường hợp biên | Mọi thứ người dùng kiểm soát được: URL, tham số, header, cookie, body JSON, tên file… |
| Giao diện | Đi theo luồng UI | Bỏ qua UI, gửi request trực tiếp (UI chỉ là một "client" trong nhiều client) |
| Kết quả | Pass/Fail theo AC | Thêm: lộ thông tin gì? Có vượt quyền không? Lỗi có bị xử lý "mở cửa" không? |

Ba kỹ thuật cơ bản của khóa 101 (LO-3) đều là phần mở rộng tự nhiên của kỹ năng QA:
1. **Sửa ID/tham số** (tampering — can thiệp dữ liệu gửi đi) → tìm lỗi A01.
2. **Thử payload injection đơn giản** (payload — chuỗi đầu vào được thiết kế để kích hoạt lỗi) → tìm lỗi A05.
3. **Quan sát thông báo lỗi và tài nguyên lộ ra** → tìm lỗi A02, A10.

### 2.5. Đạo đức & ranh giới ủy quyền (bắt buộc nhớ)
- **Ủy quyền** (authorization to test) phải **bằng văn bản**, ghi rõ hệ thống, thời gian, kỹ thuật được phép. Trong văn phòng, đó là file `projects/<tên>/04-qa/security/scope.md` (template `office/templates/security-scope.md`), do chủ văn phòng duyệt.
- Không có `scope.md` → **không** dùng kỹ thuật tấn công, kể cả trên môi trường test của chính dự án. Ví dụ thật: `projects/todo-app` chưa có `scope.md`, nên các bước `[SEC-Q06]` (payload XSS mở rộng, đo timing) giữ trạng thái Blocked.
- Phân biệt:
  - **Kiểm thử chức năng có yếu tố bảo mật** (ví dụ: A đăng nhập, gọi API lấy công việc của B, kỳ vọng 404 — `TC-ISO-003` bước 1) → nằm trong test case đã được duyệt của dự án, QA làm được.
  - **Kỹ thuật tấn công** (payload ngoài danh sách AC, quét tự động, brute force, đo timing…) → chỉ `qa-security`/`qa-pentest` làm, khi có scope.
- Khóa học này: **chỉ** thực hành trên Juice Shop chạy tại `localhost` của chính bạn. Không thử bất kỳ kỹ thuật nào lên website thật, hệ thống công ty/khách hàng, hay dự án trong `projects/` — kể cả "chỉ để thử".
- Phát hiện lỗ hổng ngoài ý muốn trên hệ thống thật (ví dụ đang test chức năng thì thấy lộ dữ liệu người khác)? → **Dừng lại**, không khai thác thêm, ghi lại tối thiểu bằng chứng, báo ngay cho `qa-security` theo `office/templates/bug-report.md` (chi tiết ở L06).

### 2.6. Juice Shop — môi trường lab
- **OWASP Juice Shop** là cửa hàng nước ép trực tuyến giả lập, cố ý chứa hơn 100 lỗ hổng dạng "challenge" (thử thách), chấm theo sao (1–6★). Có trang **Score Board** theo dõi challenge đã giải.
- Khóa này ghim phiên bản **`bkimminich/juice-shop:v20.5.0`** (phát hành 2026-11-28, image có cho `amd64` và `arm64`). Tên challenge trong bài khớp với phiên bản này; phiên bản khác có thể đổi tên/cách giải.

## 3. Ví dụ thực hành

### 3.1. Dựng Juice Shop chỉ lắng nghe trên loopback
```bash
docker pull bkimminich/juice-shop:v20.5.0
docker run --rm --name juice-shop -p 127.0.0.1:3000:3000 bkimminich/juice-shop:v20.5.0
```
Giải thích:
- `--rm`: xóa container khi dừng → không để lại ứng dụng có lỗ hổng chạy ngầm.
- `-p 127.0.0.1:3000:3000`: chỉ mở cổng trên **loopback** (địa chỉ nội bộ của máy, `127.0.0.1`) → máy khác trong mạng (Wi-Fi quán cà phê, mạng công ty) **không** truy cập được. Nếu viết `-p 3000:3000`, Docker mặc định mở trên `0.0.0.0` (mọi card mạng) — biến máy bạn thành mục tiêu.

Kiểm chứng (ở cửa sổ terminal khác):
```bash
docker port juice-shop
# Kỳ vọng: 3000/tcp -> 127.0.0.1:3000
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:3000/
# Kỳ vọng: 200
```
Dừng sau khi học: `docker stop juice-shop`.

> Ghi chú kiểm chứng: các lệnh `docker` ở trên **chưa chạy thử** trên máy soạn bài (không có Docker). Tag `v20.5.0` đã được xác minh tồn tại trên Docker Hub (2026-12-05).

### 3.2. Quan sát một request như tester bảo mật
1. Mở `http://localhost:3000`, mở DevTools (F12) → tab **Network**, lọc **Fetch/XHR**.
2. Gõ "apple" vào ô tìm kiếm. Quan sát request mà ứng dụng gửi:
```http
GET /rest/products/search?q= HTTP/1.1
Host: localhost:3000
Accept: application/json, text/plain, */*
```
   Điều thú vị: tham số `q` gửi lên server lại **rỗng**, còn từ khóa "apple" nằm trên thanh địa chỉ (`http://localhost:3000/#/search?q=apple`). Ở v20.5.0, ứng dụng tải toàn bộ sản phẩm rồi **lọc ngay trong trình duyệt**. Ghi nhớ chi tiết này — nó là chìa khóa của challenge DOM XSS ở LAB02.
3. Đặt câu hỏi kiểu bảo mật (chưa cần làm gì):
   - Tham số nào do tôi kiểm soát? (`q`, và mọi thứ trong URL)
   - Server trả về gì? Có trường nào thừa không (ví dụ `deletedAt`, ID nội bộ)?
   - Nếu tham số "lạ" thì server phản hồi thế nào — lỗi gọn gàng hay lộ chi tiết?

Đây chính là thói quen sẽ dùng trong toàn bộ khóa.

## 4. Phát hiện & phòng tránh

Ở mức tổng quan, mỗi vai trò trong văn phòng chặn rủi ro OWASP ở một điểm khác nhau:

| Giai đoạn | Ai | Làm gì |
|---|---|---|
| Yêu cầu | `ba` (+ QA review) | Viết AC bảo mật rõ ràng (ví dụ BR-G1 sở hữu dữ liệu, BR-G5 hiển thị an toàn của todo-app); tham chiếu ASVS. |
| Thiết kế | `dev-manager` | Threat modeling (L05), chọn cơ chế chung: deny-by-default, query tham số hóa, framework tự escape. |
| Code | `dev-member`/`dev-lead` | Áp dụng Cheat Sheet; code review theo checklist; SAST (phân tích mã tĩnh — Static Application Security Testing). |
| Test | QA | Test case negative/security truy vết từ AC (`TC-ISO-*`, `TC-TASK-016`). |
| Test chuyên sâu | `qa-security`/`qa-pentest` | DAST (quét ứng dụng đang chạy — Dynamic AST), dependency scan, pentest — **chỉ trong scope**. |
| Vận hành | Dev/Ops | Logging & alerting (A09), vá thư viện (A03). |

Phát hiện ở mức QA cơ bản: với mỗi màn hình/API, tự hỏi nhanh 5 câu:
1. Ai được làm việc này? Người khác thử thì sao? (A01, A07)
2. Đầu vào nào đi vào câu lệnh/HTML? (A05)
3. Lỗi xảy ra thì người dùng thấy gì? (A02, A10)
4. Dữ liệu nhạy cảm có được bảo vệ khi lưu/truyền? (A04)
5. Có ai biết khi sự cố xảy ra không? (A09)

## 5. Lỗi thường gặp
- **Coi Top 10 là checklist đủ.** Top 10 chỉ là tài liệu nhận thức; muốn kiểm chứng đầy đủ dùng ASVS/WSTG.
- **Viết mã hạng mục không ghi năm** (`A05`) → nhầm lẫn giữa 2021 và 2025.
- **Dùng `-p 3000:3000`** khi chạy Juice Shop → lộ ứng dụng có lỗ hổng ra mạng.
- **"Chỉ thử một chút" trên hệ thống thật** → vẫn là truy cập trái phép. Ý định tốt không thay thế được ủy quyền.
- **Tin rằng UI chặn là đủ**: nút bị ẩn trên UI không có nghĩa API bị chặn.
- **Khai thác sâu khi vô tình thấy lỗ hổng** thay vì dừng lại và báo.

## 6. Tóm tắt
- OWASP Top 10:2025 gồm A01 Broken Access Control → A10 Mishandling of Exceptional Conditions; luôn ghi kèm năm khi dùng mã.
- So với 2021: SSRF gộp vào A01, thêm A03 Software Supply Chain Failures và A10 Mishandling of Exceptional Conditions.
- Tư duy bảo mật = hỏi "hệ thống có làm điều nó **không được** làm không?" và nhìn xuyên qua UI xuống request.
- Kỹ thuật tấn công chỉ dùng trên hệ thống có `scope.md` ủy quyền; trong khóa này chỉ trên Juice Shop tại `127.0.0.1`.
- Juice Shop ghim `v20.5.0`, chạy với `--rm -p 127.0.0.1:3000:3000`.

## 7. Tự kiểm tra nhanh
1. `A05:2021` và `A05:2025` là hai hạng mục nào? Vì sao phải ghi năm?
2. SSRF nằm ở hạng mục nào trong bản 2025?
3. Kể tên hai hạng mục mới hoặc mở rộng đáng kể trong bản 2025.
4. Vì sao lệnh lab dùng `-p 127.0.0.1:3000:3000` thay vì `-p 3000:3000`?
5. Đang test chức năng trên môi trường staging của todo-app, bạn thấy API trả về email của người dùng khác. Bạn làm gì tiếp theo, và **không** làm gì?

<details><summary>Đáp án gợi ý</summary>

1. `A05:2021` = Security Misconfiguration; `A05:2025` = Injection. Không ghi năm sẽ phân loại sai trong báo cáo.
2. A01:2025 Broken Access Control.
3. A03:2025 Software Supply Chain Failures (mở rộng từ A06:2021), A10:2025 Mishandling of Exceptional Conditions (mới).
4. Để chỉ máy của bạn truy cập được; tránh mở ứng dụng có lỗ hổng ra mạng.
5. Dừng lại, không thử thêm ID khác để "xem lộ bao nhiêu", ghi bằng chứng tối thiểu (request, response đã che dữ liệu cá nhân), báo `qa-security` qua bug report. Todo-app chưa có `scope.md` nên mọi khai thác thêm đều không được phép.
</details>

## Tham khảo
- OWASP Top 10:2025 — https://owasp.org/Top10/2025/ (truy cập 2026-12-05)
- OWASP Top 10:2025 Introduction — https://owasp.org/Top10/2025/0x00_2025-Introduction/
- OWASP Top 10:2021 — https://owasp.org/Top10/2021/ (để đối chiếu)
- OWASP ASVS — https://owasp.org/www-project-application-security-verification-standard/
- OWASP Web Security Testing Guide — https://owasp.org/www-project-web-security-testing-guide/
- OWASP Juice Shop v20.5.0 release — https://github.com/juice-shop/juice-shop/releases/tag/v20.5.0
- Pwning OWASP Juice Shop (sách hướng dẫn chính thức) — https://pwning.owasp-juice.shop/
- Template nội bộ: `office/templates/security-scope.md`, `office/templates/bug-report.md`

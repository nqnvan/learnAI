# SEC-101: SME review (qa-security)

| Trường | Giá trị |
|---|---|
| Khóa | SEC-101: OWASP Top 10 nhập môn (bản 2025) |
| Người review | `qa-security` (SME) |
| Ngày | 2026-12-05 |
| Phạm vi review | `syllabus.md`, `lessons/L01–L06`, `labs/LAB01–LAB04`, `labs/solutions/*`, `quiz.md`, `quiz-answers.md` |
| Loại review | Nội dung giảng dạy, không kiểm thử hệ thống nào (không cần `scope.md`) |
| Kết luận | **Approved** (vòng 2, 2026-12-05): không còn lỗi Major. Vòng 1 là Changes Requested |

## 1. Cách review và nguồn đã đối chiếu
- **OWASP Top 10:2025**: đã tải https://owasp.org/Top10/2025/ và 10 trang hạng mục ngày 2026-12-05. Tên và thứ tự A01–A10 trong đề cương và L01 **khớp hoàn toàn** bản chính thức, nên Q-01 có thể đóng phần "xác nhận danh sách". Đã đối chiếu danh sách CWE chính thức và các ví dụ (Scenario) của A01, A02, A09, A10 cho các trường hợp chồng lấn.
- **OWASP WSTG**: bản ổn định mới nhất là **v4.2** (GitHub release 2020-12-03). Trang dự án ghi "We are currently developing release version 5.0", nên L06 ghi "v4.2" là **đúng**.
- **Juice Shop v20.5.0**: GitHub release `v20.5.0` phát hành 2026-11-28. Docker Hub tag `v20.5.0` có `amd64` và `arm64`, digest `sha256:c9fee339…dd09` khớp L04. Đã đọc mã nguồn tại tag (`challenges.yml`, `server.ts`, `package.json`, `routes/{login,basket,currentUser,fileServer,verify,metrics}.ts`, `lib/insecurity.ts`, `search-result.component.ts`, `app.guard.ts`, `Dockerfile`). Tên, số sao, category và key của **13/13 challenge** dùng trong lab đều đúng. *Reflected XSS* có `disabledEnv: Docker` (đúng như L03/LAB02). Các dòng code trích dẫn đều có thật: `serveIndex('ftp')`, `app.use(errorhandler())`, `errorhandler.title … Express`, `cors()` kèm chú thích "Allow everything!", `helmet.noSniff/frameguard`, `bypassSecurityTrustHtml(queryParam)`, `BasketModel.findOne({ where: { id } })`, câu SQL ghép chuỗi trong login, `createHash('md5')`, `fields` trong whoami (đọc `req.cookies.token`), điều kiện giải `misplacedIacFiles`, `WORKDIR /juice-shop`, `npm run sbom`. Express `^4.22.1`, nên tiêu đề "Express 4.x.x" hợp lý.
- **Demo chạy cục bộ** (Node v26.13.1, Python 3.13, chỉ `127.0.0.1`): `sqli_demo.py`, `escape_demo.mjs`, `idor_demo.mjs`, `hash-demo.mjs`, `error-demo.mjs`, lệnh SRI `openssl`, `base64`. Output đều **khớp** output in trong bài (trừ phần ngẫu nhiên: salt, `requestId`).
- **Tham chiếu nội bộ todo-app**: các file được trích dẫn đều tồn tại (`prd.md`, `00-brief.md`, `tech-design.md`, `test-strategy.md`, `TC-ISO-003/015`, `TC-TASK-016`, `US-002-login.md`, `US-010-data-isolation.md`). `04-qa/security/` chưa có `scope.md`, đúng như bài mô tả (Blocked Q-06). US-002 BR5 (session fixation) có thật.

## 2. Bảng phát hiện

| ID | File | Mức | Mô tả | Đề xuất | Trạng thái |
|---|---|---|---|---|---|
| R-01 | `quiz.md` Q08, `quiz-answers.md` Q08 | **Major** | Q08 có **hai đáp án bảo vệ được**. Theo OWASP 2025, A01 khuyến nghị nguyên văn *"Disable web server directory listing and ensure file metadata (e.g., .git) and backup files are not present within web roots"*, và danh sách CWE của **A01** chứa CWE-548 (directory listing), CWE-538, CWE-219 (file nhạy cảm trong web root), CWE-552. A02 cũng có Scenario #2 về directory listing. Vì vậy giải thích "C sai" mâu thuẫn với văn bản OWASP. Đây là câu tính vào điều kiện LO-2 (≥ 4/5): người học đọc OWASP gốc rồi chọn A01 sẽ bị chấm sai một cách không công bằng. | Thay phương án C bằng một nhiễu sai rõ ràng (ví dụ `A07:2025 Authentication Failures` hoặc `A08:2025 Software or Data Integrity Failures`). Giữ B là đáp án. Trong giải thích, thêm một câu: "A01 là hạng mục liên quan (OWASP 2025 map CWE-548/538/219 vào A01); khóa chọn A02 theo quy tắc 'thứ cần sửa là cấu hình/đóng gói'". Nếu muốn giữ nhiễu gần, đổi tình huống sao cho A01 thực sự sai. | Đã sửa (vòng 2) |
| R-02 | `lessons/L05` mục 2.2 và mục 7 câu 4; `labs/LAB03` bảng Phần D (D1); `labs/solutions/LAB03-solution.md` D1 | Major | Bài khẳng định "A09 nói về việc thiếu log/cảnh báo, không nói về việc endpoint giám sát bị lộ". Điều này **sai so với văn bản A09:2025**: trang A09 liệt kê *"vulnerable to sensitive information leakage by making logging and alerting events visible to a user or an attacker (see A01:2025)"*. Kết luận xếp *Exposed Metrics* vào A02 vẫn hợp lý (nguyên nhân gốc cần sửa là cấu hình), nhưng không được dạy rằng A09 "không liên quan". | Đã sửa câu khẳng định sai: giữ A02 là đề xuất, ghi rõ OWASP A09 có nêu trường hợp này (kèm tham chiếu A01), và chấp nhận A09/A01 nếu người học lập luận được. Đã đồng bộ LAB03 D1 và lời giải D1. | Đã sửa |
| R-03 | `lessons/L05` mục 3.2; `labs/LAB03` Phần B; `LAB03-solution` Phần B và bảng E; `LAB04-solution` mục 2; `quiz-answers.md` Q11 | Minor | Phân loại *Error Handling* **không nhất quán với quy tắc của chính khóa học**. L04 mục 2.1 dạy: "lỗi do bật/tắt sai cấu hình → A02; code không lường trước → A10". L05 mục 5.7 và LAB03-solution dạy: "chọn hạng mục chính theo thứ cần sửa". Với Juice Shop, thứ cần sửa là `app.use(errorhandler())` bật ở mọi môi trường (cấu hình), còn `fileServer.ts` đã chủ động từ chối file (403). Ngoài ra: A02:2025 Scenario #3 mô tả đúng tình huống này (*"configuration allows detailed error messages, such as stack traces … component versions"*), và Juice Shop xếp challenge vào "Security Misconfiguration". Thế nhưng khóa lại ghi A10 là chính, A02 là phụ. Trả lời câu giảng viên tự hỏi: **A02 nên là hạng mục chính, A10 (CWE-209/CWE-550) là phụ**. Hai hạng mục đều có cơ sở, và LAB03-solution đã ghi "chấp nhận cả hai", nên ảnh hưởng tới việc chấm thấp; vì vậy xếp Minor. | (1) Đổi thành "A02 chính, A10 phụ" ở L05 3.2, LAB03 Phần B (tiêu đề "A02/A10"), bảng E của LAB03-solution, LAB04-solution, giải thích Q11. Hoặc giữ A10 nhưng phải sửa quy tắc ở L04/L05 cho khớp. (2) Ghi rõ trong LAB04-solution mục 2: "R6: chấp nhận A02 hoặc A10 nếu có giải thích". (3) Ví dụ A10 "thuần" nên dùng lỗi `'` ở form login (ngoại lệ DB không được xử lý → 500) hoặc `JSON.parse` trong `error-demo.mjs`. | Đã sửa (vòng 2) |
| R-04 | `lessons/L04` mục 2.1 (ghi chú chồng lấn) | Minor | Ghi "CWE-209 được OWASP 2025 nêu ở cả A02 và A10". Thực tế CWE-209 chỉ có trong danh sách CWE của **A10** (cùng CWE-550, CWE-215). A02 nêu tình huống này trong phần mô tả và Scenario #3, không map CWE-209. | Đã viết lại câu cho chính xác (A02: mô tả + Scenario #3; A10: CWE-209, CWE-550). | Đã sửa |
| R-05 | `LAB03-solution` Phần A và bảng E; `LAB04-solution` 1.1; `lessons/L06` mục 7 câu 1 | Minor | *Confidential Document* được xếp A02 kèm "CWE-548, CWE-538", nhưng hai CWE này OWASP 2025 map vào **A01**. Trích dẫn CWE và hạng mục mâu thuẫn nhau (cùng gốc với R-01). | Đã giữ A02 làm hạng mục đề xuất (có A02 Scenario #2 làm căn cứ), đồng thời ghi rõ CWE-548/538 thuộc A01:2025 và chấp nhận A01 là hạng mục liên quan hoặc thay thế. L06 câu 1 đã thêm "liên quan A01". | Đã sửa |
| R-06 | `quiz.md` Q02, `lessons/L02` mục 2.3 | Minor | Q02 (LO-1) hỏi về **session fixation** nhưng không bài nào dạy khái niệm này, nên câu hỏi kiểm tra nội dung chưa học. | Đã thêm một gạch đầu dòng về session fixation vào L02 mục 2.3, phần "Quản lý phiên", có liên hệ todo-app US-002 BR5. Giảng viên có thể biên tập lại câu chữ. | Đã sửa |
| R-07 | `quiz.md` Q10, `quiz-answers.md` Q10 | Minor | Phương án nhiễu C (A07) khá gần đáp án: "3.000 lần đăng nhập sai từ một IP trong 10 phút" tự nó đã là dấu hiệu thiếu rate limit (A07). Giải thích có thừa nhận điều này, nhưng câu dẫn chưa loại trừ A07. | Thêm vào câu dẫn: "(hệ thống đã trả 429 và khóa tạm đúng theo AC sau lần thứ 50)" hoặc "(rate limit hoạt động đúng AC)", để A07 rõ ràng là sai. Sửa giải thích C tương ứng. | Đã sửa (vòng 2) |
| R-08 | `quiz.md` dòng "Đạt"; `quiz-answers.md` (LO-5 bắt buộc đúng Q13, Q14); `syllabus.md` mục Đánh giá | Minor | Tiêu chí đạt quiz trong quiz (≥ 11/15 **và** ≥ 4/5 LO-2) và trong quiz-answers (LO-5 bắt buộc đúng Q13, Q14) chặt hơn tiêu chí đạt khóa trong đề cương (chỉ "quiz ≥ 70%"). Về nội dung thì hợp lý và nhất quán với LO-2, nhưng đề cương đã Approved nên cần thống nhất. | `training-manager` cập nhật mục "Đánh giá/Tiêu chí đạt khóa" của đề cương (thêm điều kiện LO-2 và LO-5), hoặc ghi rõ trong quiz rằng điều kiện LO dùng để chấm đạt LO chứ không phải điều kiện đạt quiz. | Đã sửa (training-manager, 2026-12-05): đề cương mục Đánh giá chốt "Đạt quiz = ≥ 11/15 và ≥ 4/5 LO-2" (khớp `quiz.md`), ghi điều kiện đạt từng LO theo `quiz-answers.md`, và thêm điều kiện đạt khóa bắt buộc đúng Q13, Q14 |
| R-09 | `labs/LAB01`, `labs/LAB02`, `labs/LAB03` (mục Nộp bài) | Minor | Hai giảng viên dùng placeholder khác nhau (`<tên-bạn>` ở phần 1, `<người-học>` ở phần 2) và tên file khác mẫu (`LAB03.md` so với `LAB0x-notes.md`). | Đã thống nhất thành `training/learners/<người-học>/SEC-101/LAB0x-notes.md`; LAB04 giữ thư mục `LAB04/`, đúng như yêu cầu của lab này. | Đã sửa |
| R-10 | `labs/LAB03`, `labs/LAB04` (Môi trường) | Minor | Phần 2 chạy container không có `--name juice-shop` và không có bước `docker port`, khác phần 1. Trong khi đó tiêu chí hoàn thành của LAB03 đòi chứng minh "chỉ lắng nghe 127.0.0.1" mà chỉ yêu cầu output kiểm tra phiên bản, vốn không chứng minh được điều đó. | Đã thêm `--name juice-shop` và `docker port juice-shop` vào LAB03, LAB04; tiêu chí LAB03 yêu cầu dán output `docker port`. | Đã sửa |
| R-11 | `lessons/L02` mục 1 | Minor | Ghi "22 test case `TC-ISO-*`", trong khi `projects/todo-app/04-qa/test-cases/` hiện có 23 (TC-ISO-001…023). | Đã sửa thành 23, kèm mốc ngày. | Đã sửa |
| R-12 | `labs/solutions/LAB04-solution.md` mục 2 (Admin Section) | Minor | Ghi "chỉ vào được sau khi đã là admin (qua SQLi)", nhưng LAB01 vào admin bằng mật khẩu yếu. | Đã sửa thành "qua SQLi hoặc mật khẩu yếu … hệ quả của *Login Admin* / *Password Strength*". | Đã sửa |
| R-13 | `lessons/L06` mục Tham khảo | Minor | "WSTG v4.2" là **đúng** (bản ổn định mới nhất, v5.0 đang phát triển) nhưng link trỏ trang dự án chung. | Đã ghi chú trạng thái phiên bản và trỏ link tới trang v4.2 (`/v42/`, chuyển hướng tới `wstg.owasp.org/v4.2/`). | Đã sửa |
| R-14 | `quiz.md` (độ phủ LO-1) | Minor | 5 câu LO-1 chỉ phủ A01/A07, A05, A04, A03. A06, A09, A10 chỉ được kiểm qua câu LO-2, còn **A08 không có câu nào** trong quiz hay lab bắt buộc. LO-1 yêu cầu "giải thích từng hạng mục". | Không chặn. Ở lần sửa tới: thêm hoặc thay một câu về A08 (SRI, mass assignment hoặc kiểm chữ ký cập nhật), ví dụ thay Q05 bằng câu kết hợp A03/A08. Hoặc ghi rõ trong đề cương rằng LO-1 được kiểm theo mẫu đại diện. | Đã sửa (vòng 2) |
| R-15 | `training/catalog.md` | Minor | Catalog ghi SEC-101 trạng thái `Draft`, trong khi đề cương đã `Approved` (nằm ngoài thư mục khóa, không sửa). | `training-manager` cập nhật trạng thái catalog sau khi khóa được phê duyệt. | Đã sửa (training-manager, 2026-12-05): catalog → `Published` |
| R-16 | Phần 1 và phần 2 (định dạng) | Minor | Khác biệt trình bày: phần 1 đặt hạng mục trong tiêu đề bài ("SEC-101-L02: … (A01:2025, A07:2025)"), phần 2 tách thành dòng riêng; mục "Tự kiểm tra" dùng "Đáp án gợi ý" và "Gợi ý đáp án"; dấu gạch ngang dùng không đồng nhất. Không ảnh hưởng độ chính xác. | Tùy chọn: thống nhất theo `office/templates/lesson.md` ở lần biên tập tới. | Sửa một phần (vòng 2); phần còn lại tùy chọn |
| R-17 | `syllabus.md` (Truy vết LO và thời lượng) | Minor | Phát sinh ở vòng 2. LAB03 Phần C2 nay kiểm LO-1 cho A08 và thời lượng LAB03 tăng lên 50 phút, nhưng bảng "Truy vết LO → đánh giá" của đề cương vẫn ghi LO-1 chỉ được kiểm bằng quiz, và thời lượng lab vẫn ghi ~45 phút. | `training-manager` gộp vào đợt cập nhật R-08: thêm "LAB03 Phần C2 (A08)" vào dòng LO-1, chỉnh thời lượng nếu cần. | Đã sửa (training-manager, 2026-12-05): bảng truy vết LO-1 thêm LAB03 Phần C2 (A08); bảng Lab ghi LAB03 ~50 phút; tổng thời lượng tính lại 475–505 phút |

## 3. Đánh giá theo 4 tiêu chí

### 3.1 Độ chính xác kỹ thuật
- Tên, thứ tự và bảng đối chiếu 2025 ↔ 2021: **đúng**. SSRF gộp vào A01, A03 mở rộng từ A06:2021, A10 mới với 24 CWE, A09 đổi "Monitoring" thành "Alerting": đúng theo trang chính thức.
- Định nghĩa, ví dụ và phần phòng tránh của A01–A10: chính xác ở mức 101. Các điểm đáng khen: phân biệt 401/403, IDOR/BOLA/BFLA, NIST SP 800-63B-4 (15 ký tự cho mật khẩu một yếu tố), encoding/encryption/hashing, ghi chú `<script>` không chạy qua `innerHTML`, fail-open/fail-closed.
- Các trường hợp chồng lấn mà giảng viên tự nghi ngờ:
  - **Exposed Metrics → A02**: chấp nhận được làm đề xuất, nhưng phải công nhận A09/A01 (R-02, đã sửa).
  - **Error Handling → A10 chính/A02 phụ**: nên đảo thành **A02 chính/A10 phụ**, hoặc sửa quy tắc cho khớp (R-03).
  - **Q08**: phương án nhiễu A01 thực tế cũng đúng theo OWASP 2025 (R-01, Major).
  - **Q10**: nhiễu A07 gần nhưng vẫn chấp nhận được; nên làm rõ câu dẫn (R-07).
- WSTG v4.2: **đúng** là bản ổn định mới nhất (R-13 chỉ bổ sung link).

### 3.2 An toàn lab
- Mọi lab và lệnh `curl` chỉ nhắm `localhost`/`127.0.0.1`. Container gắn `-p 127.0.0.1:3000:3000`, có `--rm`. Các demo Node chỉ `listen('127.0.0.1')`.
- Mỗi lab và L04/L05 đều có khối "Phạm vi/Ranh giới". L01 mục 2.5 và L06 mục 2.4–2.5 dạy rõ: cần `scope.md`, phải dừng ở quan sát, xử lý khi gặp hệ thống bên thứ ba. Vi phạm ranh giới là không đạt LAB04 bất kể điểm.
- Mỗi bài tấn công đều có phần nguyên nhân gốc, fix phía dev và test case kiểm tra lại (Nhiệm vụ 5 của LAB01/02, Phần E của LAB03, LAB04).
- Không có nội dung vượt mức 101: không dùng Burp/ZAP/sqlmap/brute force, DoS chỉ xét trên thiết kế, SSRF chỉ ở mức khái niệm, các challenge từ 3★ trở lên bị loại trừ rõ ràng.
- Hai điểm đã được xử lý đúng, chỉ lưu ý thêm:
  - LAB02 Bonus Payload tải player từ `soundcloud.com` (bên thứ ba, chỉ GET nội dung nhúng). Đây là nhiệm vụ tùy chọn và bài đã có cảnh báo, chấp nhận được.
  - LAB03 D5: thư mục `/infrastructure` còn chứa file Terraform phục vụ challenge cao hơn (`iacLeakedKeyChallenge`, giả mạo token). Lab và lời giải đã ghi "chỉ đọc để nhận biết, không dùng để tấn công tiếp". Đủ an toàn.

### 3.3 Độ phủ LO
| LO | Lab | Quiz | Nhận xét |
|---|---|---|---|
| LO-1 | (gián tiếp) | Q01–Q05 | Đủ 5 câu; Q02 đã bổ sung nội dung (R-06); A08 chưa được kiểm (R-14) |
| LO-2 | — | Q06–Q10 (5 tình huống) | Đủ; Q08 cần sửa (R-01), Q10 nên làm rõ (R-07) |
| LO-3 | LAB01 (4), LAB02 (2), LAB03 (2 + tùy chọn) | — | Có thể giải ≥ 5 challenge 1–2★; số sao và tên khớp v20.5.0 |
| LO-4 | LAB01–LAB04 (nguyên nhân & fix, TC) | Q11, Q12 | Đủ |
| LO-5 | LAB04 (R1–R6, R9) | Q13–Q15 (2 câu ranh giới) | Đủ, vượt yêu cầu "≥ 1 câu ranh giới" |
- Phân bổ quiz 5/5/2/3 **đúng đề cương**. Đáp án Q01–Q15 **đúng** (đã kiểm từng câu). Riêng Q08 có thêm một đáp án bảo vệ được (R-01).

### 3.4 Nhất quán giữa phần 1 và phần 2
- Thuật ngữ (IDOR/BOLA, fail-open, A0x:2025 luôn ghi kèm năm), phiên bản Juice Shop `v20.5.0`, ranh giới (`127.0.0.1`, `scope.md`, todo-app Blocked Q-06): **nhất quán**.
- Tham chiếu chéo đúng: L01 3.2 chuẩn bị cho DOM XSS ở LAB02; LAB02 chuyển Error Handling sang LAB03; LAB03 bước 14 chuyển sang LAB04; ma trận mức độ ở L06 được LAB04 dùng; lời giải LAB04 tái sử dụng kết quả của các lab trước.
- Đã sửa: nơi nộp bài và placeholder (R-09), lệnh chạy container (R-10). Còn lại: phân loại Error Handling (R-03) và khác biệt trình bày (R-16).

## 3b. Vòng 2 (2026-12-05): review phần thay đổi
Chỉ review các phần giảng viên đã sửa theo vòng 1.

| ID | Kiểm tra | Kết quả |
|---|---|---|
| R-01 | `quiz.md` Q08: phương án C đổi thành `A07:2025 Authentication Failures`. `quiz-answers.md`: giải thích B nêu A01 là hạng mục liên quan (CWE-548/538/219) và lý do chọn A02; giải thích C viết lại | Đạt. Q08 giờ chỉ còn một đáp án bảo vệ được. A07 là nhiễu sai rõ ràng (không có bước xác thực nào). |
| R-03 | L04 mục 2.1 (ví dụ Error Handling), L05 mục 3.2 và mục 5 điểm 7, LAB03 Phần B ("A02/A10"), LAB03-solution Phần B và bảng E, LAB04-solution mục 2 (thêm câu R6 chấp nhận A02 hoặc A10), quiz-answers Q02 D và Q11 | Đạt và nhất quán. Mọi nơi ghi **A02 chính** (OWASP A02:2025 Scenario #3, `errorhandler` bật ở mọi môi trường), **A10 phụ** (CWE-209/550). Quy tắc "chọn theo thứ cần sửa" khớp giữa L04, L05 và các lời giải. Ví dụ A10 "thuần" ở L05 3.2 (`'` ở form login → ngoại lệ không bắt; `err.stack` trong `error-demo.mjs`) đúng với mã nguồn và nhất quán với L06 3.3 và Q15 (A05 + A10). |
| R-07 | Q10: câu dẫn thêm "(rate limit hoạt động đúng AC: từ lần thứ 51 trả 429 và khóa tạm…)"; giải thích C viết lại | Đạt. A07 đã bị loại trừ rõ. Số 51 khớp giới hạn 50 lần/15 phút/IP mà L05 3.3 dùng. |
| R-14 | LAB03 Phần C2 (A08, SRI, bước 12a–12c, gợi ý, tiêu chí, nộp bài) + lời giải C2 trong LAB03-solution | Đạt. Đã tự chạy lại: hash ở 12a và 12b **khớp** lời giải (`sha384-3VTz…wdtp`, `sha384-rb5t…252R`). Bài chạy hoàn toàn cục bộ: file 12b chỉ là chuỗi, không thực thi; domain `attacker.example` là tên dành riêng (RFC 2606). Ghi chú về Google Fonts **đúng** với `frontend/src/index.html` v20.5.0. Đáp án phân biệt A08 và A03 chính xác. A08 nay đã được kiểm (LO-1). |
| R-16 | Nhãn "Đáp án gợi ý" ở L01–L06 | Đạt phần đã sửa (6/6 bài cùng nhãn). Khác biệt còn lại (vị trí hạng mục ở tiêu đề, dấu gạch ngang) chỉ là trình bày, tùy chọn. |

Phát sinh mới: R-17 (Minor, không chặn). Không phát hiện lỗi mới nào khác trong phần thay đổi.

**Kết luận vòng 2: Approved.** Không còn lỗi Major. R-08, R-15, R-17 là Minor, do `training-manager` xử lý, không chặn. Các mục ở phần 4 vẫn cần chạy xác minh khi có Docker. Đây không phải điều kiện chặn phê duyệt nội dung, nhưng nên làm trước buổi học đầu tiên.

## 4. Cần chạy xác minh khi có Docker
Chạy trên `bkimminich/juice-shop:v20.5.0` tại `127.0.0.1:3000` (tốt nhất pull theo digest `sha256:c9fee339…dd09`). Ghi kết quả vào mục Lịch sử của file này.
1. **Môi trường (L01, LAB01–04)**: `docker pull`/`run` chạy được trên Apple Silicon; `docker port juice-shop` → `3000/tcp -> 127.0.0.1:3000`; `curl … /` → 200; `GET /rest/admin/application-version` → `{"version":"20.5.0"}`; `docker images --digests` khớp digest ở L04.
2. **L01 3.2**: tìm "apple" gửi `GET /rest/products/search?q=` với `q` rỗng.
3. **LAB01**: Score Board tìm được qua `main.js` (`score-board`); `bid` nằm trong Session Storage, `token` trong Local Storage; đổi `bid` thành 1 → `GET /rest/basket/1` trả 200 kèm `UserId: 1` và challenge View Basket được giải (kể cả cách gọi bằng `curl`); `#/administration` với user thường chuyển sang trang 403; review của `admin@juice-sh.op` hiển thị ở trang sản phẩm; `admin123` giải Password Strength và đồng thời đánh dấu Login Admin; Admin Section hiển thị danh sách user và feedback.
4. **LAB02 / L03 3.2**: email `'` → 500 với body chứa `SQLITE_ERROR` và Error Handling tự được giải; `' OR 1=1--` và `admin@juice-sh.op'--` đăng nhập thành admin (response có `umail`); lệnh `curl` với quoting ở L03 hoạt động; DOM XSS bằng `<iframe src="javascript:alert(\`xss\`)">` ở ô tìm kiếm, Network không chứa payload; Bonus Payload (cần Internet); Score Board hiển thị *Reflected XSS* ở trạng thái bị tắt trong Docker.
5. **LAB03 / L04 3.1 / L05 3.2**: `/ftp` liệt kê đúng danh sách file như lời giải; `acquisitions.md` giải Confidential Document; `/ftp/eastere.gg` → 403, có stack trace chứa `/juice-shop/build/routes/fileServer.js`, `<title>OWASP Juice Shop (Express 4.22.x)</title>`, giải Error Handling; `/ftp/a/b` → 403 "forward slashes".
6. **LAB03 Phần C**: bảng header thực tế (kỳ vọng: không có CSP, không có HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Access-Control-Allow-Origin: *`, `Permissions-Policy: payment=(self)`, `X-Recruiting`, không có `X-Powered-By`). Kiểm tra thêm `curl -I` (HEAD) có trả đủ header.
7. **LAB03 Phần D**: `/metrics` (tên metric, tiền tố `juiceshop_`); route Privacy Policy `#/privacy-security/privacy-policy`; `GET /rest/user/whoami?fields=id,email,password` trong tab trình duyệt (cookie `token`) trả hash 32 ký tự hex và giải Password Hash Leak; feedback chứa `md5` giải Weird Crypto (có captcha); `/infrastructure` có listing và mở `Dockerfile` giải Misplaced IaC Files.
8. **LAB04-solution**: chạy TC-SEC-JS-001 trên bản chưa sửa, ghi hành vi của `/ftp/ACQUISITIONS.md` trong container Linux.
9. **Ngoài Docker, nên chạy lại định kỳ**: `npm audit` và `npm sbom` ở L04 3.3, `npm audit signatures` ở L04 3.4. Danh sách advisory thay đổi theo thời gian; SME **chưa** chạy lại phần này.

## 5. Việc tiếp theo
- `training-instructor`: đã xử lý R-01, R-03, R-07, R-14 và một phần R-16 (vòng 2).
- `training-manager`: đã xử lý R-08 (thống nhất tiêu chí đạt trong đề cương), R-15 (catalog), R-17 (truy vết LO-1 và thời lượng LAB03) ngày 2026-12-05; Q-01 đã đóng. Ghi nhận cho Q-01 trong `training/open-questions.md`: danh sách Top 10:2025 trong khóa đã được SME đối chiếu, khớp bản chính thức (2026-12-05).
- Sau khi có Docker: chạy danh sách mục 4 và cập nhật Lịch sử.

## Lịch sử
| Ngày | Người | Thay đổi |
|---|---|---|
| 2026-12-05 | qa-security | SME review lần 1: 16 phát hiện (2 Major, 14 Minor). Đã sửa trực tiếp 9 phát hiện, gồm 1 Major (R-02); còn 7 phát hiện cần sửa, gồm 1 Major (R-01). Kết luận: Changes Requested |
| 2026-12-05 | qa-security | Vòng 2, chỉ review delta: R-01, R-03, R-07, R-14 đạt; R-16 sửa một phần (phần còn lại tùy chọn). Phát sinh R-17 (Minor). Kết luận: **Approved**. Còn R-08, R-15, R-17 (Minor, training-manager) và danh sách xác minh khi có Docker |
| 2026-12-05 | training-manager | Xử lý R-08, R-15, R-17 (Đã sửa). Đóng Q-01. Đề cương và catalog → `Published`; đề cương có mục "Lưu ý trước buổi học đầu tiên" trỏ tới mục 4 (chưa chạy thử Juice Shop thật) |

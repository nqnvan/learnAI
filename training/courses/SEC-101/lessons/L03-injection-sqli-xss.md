# SEC-101-L03: Injection — SQL injection và XSS (A05:2025)

**LO kiểm tra:** LO-1, LO-2, LO-3, LO-4 · **Thời lượng:** 45 phút · **Tiên quyết:** L01 (L02 nên học trước)

> Lab đi kèm: `labs/LAB02-injection.md`

## 1. Tại sao cần biết?

Injection là một trong những loại lỗ hổng lâu đời và gây thiệt hại lớn nhất: một ô nhập liệu sai cách có thể cho phép đăng nhập không cần mật khẩu, đọc toàn bộ cơ sở dữ liệu, hoặc chạy JavaScript trên trình duyệt của người dùng khác để lấy cắp phiên đăng nhập.

Ví dụ thật trong văn phòng — dự án `projects/todo-app`:
- Quy tắc **BR-G5 (Hiển thị an toàn)** trong PRD: *"Mọi nội dung người dùng nhập (tiêu đề, mô tả) hiển thị dạng văn bản thuần, không thực thi HTML/script."*
- Test case **`TC-TASK-016`** kiểm tra đúng quy tắc này với dữ liệu `<script>alert(1)</script>` và `<img src=x onerror=alert(2)>`.
- Tech design ghi: *"truy vấn tham số hóa (Kysely) — không nối chuỗi SQL"*, *"output escape bởi React + CSP chặn inline script"*. Sau bài này, bạn sẽ hiểu chính xác các câu đó phòng chống điều gì và kiểm chứng chúng thế nào.

## 2. Khái niệm cốt lõi

### 2.1. Bản chất của Injection
**Injection** (chèn mã) xảy ra khi **dữ liệu** do người dùng cung cấp bị ghép vào một **câu lệnh** (SQL, HTML/JavaScript, lệnh hệ điều hành, truy vấn LDAP/NoSQL…) và trình thông dịch hiểu một phần dữ liệu đó thành **lệnh**.

Nguyên tắc gốc: **không tin dữ liệu đầu vào** (never trust user input). "Đầu vào" là mọi thứ client kiểm soát: form, URL, tham số, header, cookie, body JSON, tên file upload, cả dữ liệu đã lưu trong DB từ trước (nếu ban đầu do người dùng nhập).

```mermaid
flowchart LR
  I[Đầu vào người dùng] -->|ghép chuỗi| C[Câu lệnh SQL/HTML]
  C --> P[Trình thông dịch: DB / trình duyệt]
  P -->|dữ liệu bị hiểu thành lệnh| X[Hành vi ngoài ý muốn]
  I -.->|tách riêng: parameter / encode| S[Luôn chỉ là dữ liệu]
```

Bản 2025 xếp Injection ở **A05:2025** (bản 2021 là A03:2021) và **bao gồm XSS**.

### 2.2. SQL Injection (SQLi)
**SQL injection**: đầu vào làm thay đổi cấu trúc câu SQL.

Ví dụ thật — dòng code trong Juice Shop v20.5.0 (`routes/login.ts`), xử lý form đăng nhập:
```javascript
models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, ...)
```
Email do người dùng nhập được **ghép thẳng** vào chuỗi SQL. Nếu nhập email là `' OR 1=1--`:
```sql
SELECT * FROM Users WHERE email = '' OR 1=1--' AND password = '...' AND deletedAt IS NULL
```
- `'` đóng chuỗi email sớm.
- `OR 1=1` làm điều kiện luôn đúng → trả về mọi user, ứng dụng lấy dòng đầu tiên (thường là admin).
- `--` là chú thích trong SQL → phần kiểm tra mật khẩu bị vô hiệu.

Các dạng bạn sẽ nghe tới (chỉ cần biết tên ở mức 101):
- **Classic / in-band**: kết quả hiện ngay trên phản hồi (ví dụ trên).
- **Error-based**: thông báo lỗi SQL lộ ra giúp kẻ tấn công đoán cấu trúc DB (liên quan A02/A10).
- **UNION-based**: dùng `UNION SELECT` để kéo dữ liệu bảng khác.
- **Blind** (mù): không thấy kết quả, suy ra qua đúng/sai hoặc thời gian phản hồi.

### 2.3. Cross-Site Scripting (XSS)
**XSS**: kẻ tấn công làm trình duyệt của nạn nhân chạy JavaScript do mình chèn vào, trong ngữ cảnh (origin) của trang web bị lỗi → đọc được dữ liệu trang, gọi API thay nạn nhân, lấy token trong `localStorage`, giả mạo giao diện.

| Loại | Payload nằm ở đâu | Ai bị ảnh hưởng | Ví dụ |
|---|---|---|---|
| **Reflected** (phản chiếu) | Trong request (URL/tham số), server phản chiếu vào HTML trả về | Người bấm vào link độc | `/search?q=<script>...` và server in `q` ra trang |
| **Stored** (lưu trữ) | Được lưu vào DB, hiển thị cho người khác | Mọi người xem dữ liệu đó | Tiêu đề công việc chứa `<img onerror=...>` (đúng thứ `TC-TASK-016` kiểm tra) |
| **DOM-based** | JavaScript **phía client** lấy dữ liệu (thường từ URL) và chèn vào DOM; server có thể không hề thấy payload | Người mở link độc | Juice Shop: ô tìm kiếm |

Ví dụ thật — Juice Shop v20.5.0 (`frontend/src/app/search-result/search-result.component.ts`):
```typescript
let queryParam: string = this.route.snapshot.queryParams.q
...
this.searchValue = this.sanitizer.bypassSecurityTrustHtml(queryParam)
```
Angular mặc định **tự làm sạch** HTML. Nhưng dev đã gọi `bypassSecurityTrustHtml` — nghĩa đen là "bỏ qua kiểm tra bảo mật, tin chuỗi này là HTML an toàn" — trên giá trị lấy từ URL. Kết quả: DOM XSS.

> Lưu ý phiên bản: challenge **Reflected XSS** của Juice Shop bị **tắt khi chạy trong Docker** (thuộc nhóm "Danger Zone", `disabledEnv: Docker`). Vì vậy LAB02 dùng **DOM XSS**.

### 2.4. Các injection khác (biết tên)
- **OS command injection**: đầu vào ghép vào lệnh shell (`ping ${host}`).
- **NoSQL injection**: gửi object `{"$ne": null}` thay cho chuỗi trong truy vấn MongoDB.
- **Template injection (SSTI)**, **LDAP injection**, **header injection**.
Cùng một gốc: dữ liệu bị trộn với lệnh.

## 3. Ví dụ thực hành

### 3.1. SQLi và parameterized query — chạy được trên máy bạn
Mô phỏng đúng câu SQL đăng nhập của Juice Shop bằng Python + SQLite có sẵn (không cần cài gì):

```python
# sqli_demo.py — chạy: python3 sqli_demo.py
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE Users (id INTEGER PRIMARY KEY, email TEXT, password TEXT)")
db.executemany("INSERT INTO Users (email, password) VALUES (?, ?)", [
    ("admin@juice-sh.op", "hash-of-admin-password"),
    ("jim@juice-sh.op", "hash-of-jim-password"),
])

def login_vulnerable(email, password_hash):
    # SAI: ghép chuỗi đầu vào vào câu SQL
    sql = f"SELECT id, email FROM Users WHERE email = '{email}' AND password = '{password_hash}'"
    print("SQL thực thi:", sql)
    return db.execute(sql).fetchone()

def login_safe(email, password_hash):
    # ĐÚNG: parameterized query, dữ liệu đi riêng, không thành code SQL
    sql = "SELECT id, email FROM Users WHERE email = ? AND password = ?"
    return db.execute(sql, (email, password_hash)).fetchone()

payload = "' OR 1=1--"
print("Vulnerable:", login_vulnerable(payload, "bat-ky"))
print("Safe      :", login_safe(payload, "bat-ky"))
```
Kết quả đã chạy thử (Python 3.13, 2026-12-05):
```
SQL thực thi: SELECT id, email FROM Users WHERE email = '' OR 1=1--' AND password = 'bat-ky'
Vulnerable: (1, 'admin@juice-sh.op')
Safe      : None
```
Giải thích: với **parameterized query** (truy vấn tham số hóa, còn gọi là *prepared statement*), câu SQL được gửi cho DB **trước** với chỗ trống `?`, dữ liệu gửi **sau** và luôn được coi là giá trị — chuỗi `' OR 1=1--` chỉ là một email kỳ lạ không tồn tại.

### 3.2. Request SQLi lên Juice Shop (dùng trong LAB02)
```http
POST /rest/user/login HTTP/1.1
Host: localhost:3000
Content-Type: application/json

{"email":"' OR 1=1--","password":"x"}
```
Phản hồi mong đợi: HTTP 200 với dạng `{"authentication":{"token":"...","bid":<số>,"umail":"admin@juice-sh.op"}}` (admin là dòng đầu tiên trong bảng Users).
So sánh với email bình thường sai mật khẩu → HTTP 401 `Invalid email or password.`

Tương đương bằng `curl` (chỉ nhắm Juice Shop local; **chưa chạy thử** vì máy soạn bài không có Docker):
```bash
curl -s -X POST http://127.0.0.1:3000/rest/user/login \
  -H 'Content-Type: application/json' \
  -d '{"email":"'"'"' OR 1=1--","password":"x"}'
```

### 3.3. Output encoding — chạy được trên máy bạn
```javascript
// escape_demo.mjs — chạy: node escape_demo.mjs
// Output encoding cho ngữ cảnh HTML body
function escapeHtml(s) {
  return String(s)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#x27;');
}
const q = '<iframe src="javascript:alert(`xss`)">';
console.log('Không encode:', `<p>Kết quả cho: ${q}</p>`);
console.log('Có encode   :', `<p>Kết quả cho: ${escapeHtml(q)}</p>`);
```
Kết quả đã chạy thử (Node v26, 2026-12-05):
```
Không encode: <p>Kết quả cho: <iframe src="javascript:alert(`xss`)"></p>
Có encode   : <p>Kết quả cho: &lt;iframe src=&quot;javascript:alert(`xss`)&quot;&gt;</p>
```
Dòng thứ hai trình duyệt sẽ hiển thị **chữ** `<iframe ...>` thay vì tạo iframe. **Output encoding** (mã hóa đầu ra) = chuyển ký tự đặc biệt thành dạng hiển thị an toàn **theo ngữ cảnh** nơi dữ liệu được chèn (HTML body, thuộc tính HTML, JavaScript, URL, CSS — mỗi nơi một quy tắc). Thực tế không tự viết hàm như trên mà dùng cơ chế sẵn của framework (React/Angular tự escape) hoặc thư viện đã kiểm chứng.

### 3.4. Thăm dò XSS an toàn khi test (trên hệ thống được phép)
Trước khi dùng payload có script, QA có thể dùng **chuỗi đánh dấu vô hại** để xem đầu vào có bị render thành HTML không:
```
<b>qa-marker</b>
```
- Hiển thị chữ in đậm "qa-marker" → HTML được render → nghi ngờ XSS, báo/escalate.
- Hiển thị nguyên văn `<b>qa-marker</b>` → đã được encode (đúng kỳ vọng như `TC-TASK-016` bước 3).

Trên dự án thật, chỉ dùng payload có trong AC/test case đã duyệt; payload mở rộng là `[SEC-Q06]` — việc của `qa-security` khi có `scope.md`.

## 4. Phát hiện & phòng tránh

### 4.1. Phát hiện (góc QA)
- **Ký tự thăm dò SQL**: nhập `'` hoặc `"` vào ô tìm kiếm/đăng nhập. Dấu hiệu nghi ngờ: lỗi 500, thông báo chứa từ `SQLITE`, `syntax error`, `SequelizeDatabaseError`, tên bảng/cột. (Hiện tượng lộ lỗi chi tiết còn thuộc A02/A10 — xem L04/L05.)
- **So sánh hành vi**: đầu vào "lạ" làm kết quả thay đổi bất thường (đăng nhập được, danh sách nhiều hơn) → nghi SQLi.
- **XSS**: dùng chuỗi đánh dấu (`<b>`, `<h1>`), sau đó **Inspect** DOM: dữ liệu nằm trong text node (an toàn) hay sinh ra phần tử HTML (lỗi) — đúng bước 6 của `TC-TASK-016`.
- **Kiểm tra cả hai đầu**: dữ liệu được lưu nguyên văn qua API (`TC-TASK-016` bước 5) **và** hiển thị an toàn ở UI. Encode phải xảy ra khi **xuất**, không phải "lọc bỏ" khi nhận.
- **Đọc code review/PR** (nếu được mời): tìm template string ghép SQL, `innerHTML`, `bypassSecurityTrust*` (Angular), `dangerouslySetInnerHTML` (React), `v-html` (Vue), `eval`.
- Công cụ tự động (SAST, DAST, sqlmap…) → `qa-security`, trong scope.

### 4.2. Phòng tránh (góc Dev — dùng để đề xuất fix, LO-4)
| Lỗi | Biện pháp chính | Lớp phòng thủ thêm |
|---|---|---|
| SQLi | **Parameterized query** / prepared statement; dùng ORM/query builder đúng cách (không dùng hàm "raw" với chuỗi ghép — như `sequelize.query` ghép chuỗi trong Juice Shop) | Validate đầu vào theo allow-list (kiểu, độ dài, định dạng email); tài khoản DB quyền tối thiểu; không hiển thị lỗi SQL ra ngoài |
| Tên cột/bảng động (ORDER BY…) | Không tham số hóa được → chọn từ allow-list cố định | — |
| XSS (mọi loại) | **Output encoding theo ngữ cảnh**; để framework tự escape (React `{value}`, Angular interpolation) | **CSP** (Content Security Policy — header giới hạn nguồn script được chạy); cookie phiên `HttpOnly`; không lưu token trong `localStorage` |
| DOM XSS | Dùng `textContent` thay `innerHTML`; **không** dùng `bypassSecurityTrustHtml`/`dangerouslySetInnerHTML` với dữ liệu người dùng; lint chặn các API này (todo-app đã quy định) | Nếu bắt buộc render HTML: dùng sanitizer đã kiểm chứng (ví dụ DOMPurify) |
| OS command injection | Không gọi shell; dùng API thư viện với tham số tách riêng | Allow-list giá trị |

Ví dụ fix cho Juice Shop login (minh họa ý tưởng, dùng bind parameter của Sequelize):
```javascript
models.sequelize.query(
  'SELECT * FROM Users WHERE email = $email AND password = $password AND deletedAt IS NULL',
  { bind: { email: req.body.email || '', password: security.hash(req.body.password || '') }, model: UserModel, plain: true }
)
```
(Đoạn fix này **chưa chạy thử** trong mã nguồn Juice Shop; dùng để minh họa nguyên tắc — tham khảo thêm phần "Coding Challenges" trong Score Board của Juice Shop.)

Test case kiểm tra lại (regression) mẫu cho SQLi đăng nhập: *"`POST /rest/user/login` với email `' OR 1=1--`, password `x` → kỳ vọng 401, không có token; lặp lại với `admin@juice-sh.op'--` → 401."*

## 5. Lỗi thường gặp
- **"Đã validate ở frontend nên an toàn"** — kẻ tấn công gửi request thẳng tới API, bỏ qua frontend.
- **Lọc bằng danh sách đen** (xóa chữ `<script>`, `OR`, `--`): luôn có cách vòng (`<img onerror>`, `<iframe src=javascript:>`, chữ hoa/thường, mã hóa). Dùng parameterized query và output encoding thay vì blacklist.
- **Escape sai ngữ cảnh**: encode HTML nhưng chèn vào thuộc tính `href` hoặc trong `<script>` → vẫn lỗi (ví dụ `javascript:` URL).
- **Escape hai lần** → người dùng thấy `&amp;lt;` (lỗi chức năng; `TC-TASK-016` bước 3 kiểm tra `&amp;` không bị giải mã/biến dạng).
- **Chỉ thử `<script>alert(1)</script>`**: chèn qua `innerHTML`, thẻ `<script>` **không chạy**, nên test "không có alert" có thể cho kết quả sai là an toàn. Thử thêm dạng event handler như `<img src=x onerror=...>` (đã có trong `TC-TASK-016`) — trong phạm vi được phép.
- **Bỏ qua stored XSS ở màn hình khác**: dữ liệu nhập ở màn A, hiển thị ở màn B/email/báo cáo admin.

## 6. Tóm tắt
- Injection = dữ liệu bị hiểu thành lệnh; gốc rễ là trộn dữ liệu và code. A05:2025 bao gồm XSS.
- SQLi: phòng bằng **parameterized query**; Juice Shop login ghép chuỗi nên `' OR 1=1--` đăng nhập được admin.
- XSS ba loại: reflected, stored, DOM. Juice Shop DOM XSS do `bypassSecurityTrustHtml` trên tham số URL.
- Phòng XSS: **output encoding theo ngữ cảnh**, để framework tự escape, CSP, `HttpOnly`.
- QA phát hiện bằng ký tự thăm dò, chuỗi đánh dấu vô hại, Inspect DOM, so sánh hành vi; payload mở rộng/công cụ tự động là việc của đội security trong scope.

## 7. Tự kiểm tra nhanh
1. Giải thích từng phần của payload `' OR 1=1--` trong câu SQL đăng nhập.
2. Vì sao parameterized query chặn được SQLi còn "xóa dấu nháy đơn khỏi input" thì không nên dựa vào?
3. Một bình luận chứa `<img src=x onerror=alert(1)>` hiện popup cho mọi người xem bài viết. Đây là loại XSS nào? Hạng mục OWASP 2025 nào?
4. DOM XSS khác reflected XSS ở điểm nào? Vì sao có thể không thấy payload trong log server?
5. Đề xuất hai biện pháp để giảm tác động nếu XSS vẫn lọt qua.

<details><summary>Đáp án gợi ý</summary>

1. `'` đóng chuỗi email; `OR 1=1` làm điều kiện luôn đúng; `--` biến phần còn lại (kiểm tra mật khẩu) thành chú thích.
2. Parameterized query tách hẳn dữ liệu khỏi cấu trúc câu lệnh; lọc ký tự là blacklist, dễ bị vòng (ký tự khác, mã hóa, ngữ cảnh số không cần dấu nháy) và có thể làm hỏng dữ liệu hợp lệ (tên `O'Brien`).
3. Stored XSS; A05:2025 Injection.
4. DOM XSS xảy ra hoàn toàn trong JavaScript phía client; phần sau `#` của URL (như `#/search?q=...` trong Juice Shop) không được gửi lên server.
5. CSP chặn inline script; cookie phiên `HttpOnly` / không lưu token trong `localStorage`.
</details>

## Tham khảo
- OWASP Top 10:2025 — A05 Injection: https://owasp.org/Top10/2025/A05_2025-Injection/
- OWASP Cheat Sheet — SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP Cheat Sheet — Cross Site Scripting Prevention: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
- OWASP Cheat Sheet — DOM based XSS Prevention: https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html
- OWASP Community — Cross Site Scripting: https://owasp.org/www-community/attacks/xss/
- Juice Shop v20.5.0 — `routes/login.ts`, `frontend/src/app/search-result/search-result.component.ts`, `data/static/challenges.yml`: https://github.com/juice-shop/juice-shop/tree/v20.5.0
- Dự án nội bộ: `projects/todo-app/01-requirements/prd.md` (BR-G5), `projects/todo-app/04-qa/test-cases/TC-TASK-016.md`, `projects/todo-app/02-design/tech-design.md`

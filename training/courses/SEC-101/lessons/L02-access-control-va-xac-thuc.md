# SEC-101-L02: Kiểm soát truy cập & xác thực (A01:2025, A07:2025)

**LO kiểm tra:** LO-1, LO-2, LO-3, LO-4 · **Thời lượng:** 45 phút · **Tiên quyết:** L01

> Lab đi kèm: `labs/LAB01-dung-moi-truong-va-access-control.md`

## 1. Tại sao cần biết?

**A01:2025 Broken Access Control** đứng số 1 trong Top 10 cả hai bản 2021 và 2025. Đây cũng là loại lỗi **QA chức năng có lợi thế nhất để phát hiện**, vì không cần công cụ đặc biệt: chỉ cần hai tài khoản và thói quen "đổi ID thử xem".

Ví dụ thật trong văn phòng — dự án `projects/todo-app`:
- Story **US-010 (Cô lập dữ liệu)** có 23 test case `TC-ISO-*` (tính đến 2026-12-05) chỉ để chứng minh một điều: người dùng A **không** đọc/sửa/xóa được công việc của B.
- `TC-ISO-003`: *"A xem chi tiết taskB nhận 404"* — gọi `GET /api/tasks/{taskB}` bằng token của A, kỳ vọng HTTP 404 và body không chứa dữ liệu của B.
- Giả định **A-04** trong PRD: *"Sai mật khẩu 5 lần liên tiếp trong 15 phút cho cùng một email → tạm khóa đăng nhập 15 phút"* — đây là biện pháp chống brute force thuộc **A07:2025 Authentication Failures**.

Hậu quả nếu bỏ sót: một endpoint quên kiểm tra quyền là đủ để toàn bộ dữ liệu người dùng bị đọc tuần tự (ID 1, 2, 3…). Một tài khoản admin mật khẩu yếu là đủ để mất toàn quyền hệ thống.

## 2. Khái niệm cốt lõi

### 2.1. Authentication vs Authorization
| | **Authentication** (xác thực) | **Authorization** (phân quyền / kiểm soát truy cập) |
|---|---|---|
| Câu hỏi | "Bạn **là ai**?" | "Bạn **được làm gì**?" |
| Ví dụ | Đăng nhập email + mật khẩu, MFA | A được xem công việc của A, không được xem của B; chỉ admin vào trang quản trị |
| Lỗi → hạng mục | A07:2025 Authentication Failures | A01:2025 Broken Access Control |
| HTTP thường thấy | `401 Unauthorized` (thực chất nghĩa là *chưa xác thực*) | `403 Forbidden` hoặc `404 Not Found` |

```mermaid
sequenceDiagram
  participant U as Người dùng
  participant S as Server
  U->>S: POST /login (email, mật khẩu)
  S-->>U: token / cookie phiên  (Authentication)
  U->>S: GET /api/tasks/124  + token
  S->>S: token hợp lệ? (Authentication)
  S->>S: task 124 có thuộc người này không? (Authorization)
  S-->>U: 200 nếu đúng chủ, 404 nếu không
```

### 2.2. Các dạng Broken Access Control (A01:2025)
- **IDOR** (Insecure Direct Object Reference — tham chiếu trực tiếp đối tượng không an toàn), trong API còn gọi là **BOLA** (Broken Object Level Authorization): server dùng ID do client gửi (`/basket/2`) mà **không kiểm tra** đối tượng đó có thuộc người dùng hiện tại không.
- **Leo thang quyền** (privilege escalation):
  - *Ngang* (horizontal): người dùng thường truy cập dữ liệu của người dùng thường khác (IDOR là ví dụ điển hình).
  - *Dọc* (vertical): người dùng thường làm được việc của admin. Trong API gọi là **BFLA** (Broken Function Level Authorization).
- **Forced browsing** (truy cập cưỡng bức) / **đường dẫn admin ẩn**: trang quản trị chỉ "được giấu" (không có link trên menu) nhưng gõ thẳng URL là vào. Giấu không phải là bảo vệ — đó là **security through obscurity** (an ninh nhờ che giấu), không được tính là biện pháp kiểm soát.
- **Kiểm tra quyền chỉ ở phía client**: JavaScript ẩn nút / chặn route trên trình duyệt, nhưng API phía server vẫn trả dữ liệu. Ví dụ thật: Juice Shop v20.5.0 dùng `AdminGuard` (Angular, chạy trong trình duyệt) để chặn trang `#/administration` — đoạn code đọc `role` trong token ngay trên máy người dùng.
- **Sửa tham số định danh trong body**: gửi `"ownerId": "B"` khi tạo/sửa (todo-app chặn bằng BR "owner_id luôn lấy từ phiên" — `TC-ISO-007`).
- **SSRF** (Server-Side Request Forgery) — *mức khái niệm*: tính năng kiểu "nhập URL ảnh đại diện, server sẽ tải về" bị lợi dụng để server gọi vào địa chỉ nội bộ (ví dụ `http://127.0.0.1:8080/admin` hoặc dịch vụ metadata của cloud). Server có quyền truy cập mạng nội bộ mà người dùng không có → người dùng "mượn quyền" của server. Từ 2025 SSRF thuộc A01. Khóa 101 **không** thực hành SSRF; chỉ cần nhận ra dấu hiệu: *bất kỳ trường nào mà server dùng để tự gửi request đi*.

### 2.3. Authentication Failures (A07:2025)
- **Mật khẩu yếu / mặc định**: `admin123`, `password`, mật khẩu mặc định của sản phẩm.
- **Brute force** (dò mật khẩu bằng cách thử liên tục) và **credential stuffing** (dùng cặp email/mật khẩu bị lộ từ trang khác): không giới hạn số lần thử, không khóa tạm, không CAPTCHA/độ trễ.
- **Chính sách mật khẩu**: NIST SP 800-63B-4 (2025) yêu cầu mật khẩu dùng như yếu tố duy nhất tối thiểu **15 ký tự** (tối thiểu 8 nếu chỉ dùng kèm MFA), kiểm tra với danh sách mật khẩu đã lộ, và **không** áp quy tắc phối trộn ký tự (bắt buộc chữ hoa/số/ký tự đặc biệt). Điểm đáng thảo luận khi review yêu cầu: todo-app đang giả định A-02 "8–128 ký tự, có ít nhất 1 chữ cái và 1 chữ số".
- **MFA** (Multi-Factor Authentication — xác thực đa yếu tố): thiếu MFA cho tài khoản quan trọng.
- **Quản lý phiên (session management)** sai:
  - Token/session ID dự đoán được, nằm trên URL, không hết hạn.
  - Đăng xuất nhưng token cũ vẫn dùng được.
  - **Session fixation** (cố định phiên): session ID không đổi sau khi đăng nhập → kẻ gian cài sẵn một ID cho nạn nhân, chờ nạn nhân đăng nhập rồi dùng chính ID đó. Phòng tránh: luôn tạo session ID mới khi đăng nhập/đổi quyền (todo-app ghi trong tech design, US-002 BR5).
  - Cookie phiên thiếu cờ `HttpOnly` (JS đọc được → XSS lấy cắp được), `Secure` (gửi qua HTTP thường), `SameSite` (chống CSRF). Todo-app ghi rõ yêu cầu này trong NFR bảo mật của PRD.
  - Lưu token trong `localStorage` → bất kỳ XSS nào cũng đọc được (Juice Shop làm vậy: key `token`).
- **Thông báo lỗi đăng nhập phân biệt** "email không tồn tại" vs "sai mật khẩu" → giúp kẻ tấn công dò danh sách email (user enumeration).

## 3. Ví dụ thực hành

### 3.1. IDOR trên Juice Shop (giỏ hàng) — dùng trong LAB01
Sau khi đăng nhập, trình duyệt lưu ID giỏ hàng của bạn trong **Session Storage** với key `bid`, và gọi:
```http
GET /rest/basket/6 HTTP/1.1
Host: localhost:3000
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9....
```
Nếu đổi `6` thành `1`, server v20.5.0 vẫn trả giỏ hàng số 1 — vì code phía server chỉ tìm giỏ theo `id` từ URL (`BasketModel.findOne({ where: { id } })`), **không** so sánh với chủ sở hữu của token. Token chỉ chứng minh *bạn là ai* (authentication), không chứng minh *giỏ này là của bạn* (authorization).

Cách làm tương đương bằng `curl` (chỉ trên Juice Shop local; **chưa chạy thử** vì máy soạn bài không có Docker):
```bash
TOKEN='<dán token lấy từ DevTools → Application → Local Storage → token>'
curl -s -H "Authorization: Bearer $TOKEN" http://127.0.0.1:3000/rest/basket/1
```

### 3.2. Mô phỏng lỗi và cách sửa — chạy được trên máy bạn
File Node.js tối giản (không cần cài thư viện, Node ≥ 18), chỉ lắng nghe `127.0.0.1`. Hai endpoint: `/vuln/...` (lỗi IDOR) và `/safe/...` (đã sửa).

```javascript
// idor_demo.mjs — chạy: node idor_demo.mjs
import http from 'node:http';

const baskets = { 1: { owner: 'alice', items: ['Apple Juice'] }, 2: { owner: 'bob', items: ['Banana Juice'] } };
const tokens = { 'token-alice': 'alice', 'token-bob': 'bob' }; // giả lập phiên

function handler(req, res, checkOwner) {
  const user = tokens[(req.headers.authorization || '').replace('Bearer ', '')];
  if (!user) { res.writeHead(401); return res.end('{"error":"unauthenticated"}'); }
  const m = req.url.match(/^\/(vuln|safe)\/basket\/(\d+)$/);
  const basket = m && baskets[m[2]];
  // Bản an toàn: tài nguyên không thuộc người dùng -> xử lý như không tồn tại (404)
  if (!basket || (checkOwner && basket.owner !== user)) { res.writeHead(404); return res.end('{"error":"not found"}'); }
  res.writeHead(200, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify(basket));
}

http.createServer((req, res) => handler(req, res, req.url.startsWith('/safe/')))
  .listen(8081, '127.0.0.1', () => console.log('listening on http://127.0.0.1:8081'));
```

Thử (terminal khác):
```bash
curl -s -w "  [HTTP %{http_code}]\n" -H "Authorization: Bearer token-alice" http://127.0.0.1:8081/vuln/basket/2
curl -s -w "  [HTTP %{http_code}]\n" -H "Authorization: Bearer token-alice" http://127.0.0.1:8081/safe/basket/2
curl -s -w "  [HTTP %{http_code}]\n" http://127.0.0.1:8081/safe/basket/1
```
Kết quả đã chạy thử (Node v26, 2026-12-05):
```
{"owner":"bob","items":["Banana Juice"]}  [HTTP 200]   <- alice đọc được giỏ của bob: IDOR
{"error":"not found"}  [HTTP 404]                       <- đã sửa: kiểm tra chủ sở hữu
{"error":"unauthenticated"}  [HTTP 401]                 <- không token: lỗi xác thực
```
Bài học: bản sửa **chỉ thêm một điều kiện** `basket.owner !== user` ở **server**. Lỗi IDOR thường rất nhỏ trong code nhưng tác động rất lớn.

### 3.3. Trang admin ẩn & mật khẩu yếu trên Juice Shop
- Menu không có link "Administration", nhưng file JavaScript của ứng dụng (`main.js`, xem ở DevTools → Sources) chứa danh sách route, trong đó có `administration`. Đây là *forced browsing*.
- Trang đó chặn người dùng thường bằng kiểm tra `role === 'admin'` trong token — người dùng thường gõ `#/administration` sẽ bị chuyển sang trang 403.
- Tài khoản admin `admin@juice-sh.op` dùng mật khẩu nằm trong top các mật khẩu phổ biến (A07). LAB01 để bạn tự đoán.

## 4. Phát hiện & phòng tránh

### 4.1. Phát hiện (góc QA)
- **Kỹ thuật hai tài khoản**: luôn chuẩn bị ít nhất A, B (cùng vai trò) và một tài khoản quyền thấp hơn admin. Với mỗi API có ID: gọi bằng token A trên tài nguyên của B → kỳ vọng 403/404 và **không có dữ liệu** của B trong body. Đối chứng: token B trên tài nguyên B → 200 (`TC-ISO-003` bước 1–2 làm đúng mẫu này).
- **Ma trận phân quyền**: bảng *vai trò × chức năng × kỳ vọng*. Todo-app tech design còn tự sinh ma trận từ bảng route.
- **Gọi thẳng API** mà UI ẩn đi (nút xóa, trang admin) bằng tài khoản không có quyền.
- **Xem Network** khi dùng app: ID nào nằm trong URL/body/storage? ID tuần tự (1, 2, 3) dễ đoán hơn UUID — nhưng UUID **không** thay thế kiểm tra quyền.
- **Xác thực**: thử đăng nhập sai nhiều lần (trên hệ thống của mình theo AC — ví dụ AC lockout 5 lần của todo-app); kiểm tra thông báo lỗi có giống nhau giữa "email sai" và "mật khẩu sai"; đăng xuất rồi dùng lại token cũ; kiểm tra cờ cookie ở DevTools → Application → Cookies.
- Brute force với danh sách mật khẩu, công cụ tự động → **chỉ `qa-security`/`qa-pentest`, khi có `scope.md`**.

### 4.2. Phòng tránh (góc Dev — dùng để đề xuất fix, LO-4)
| Lỗi | Biện pháp |
|---|---|
| IDOR/BOLA | Kiểm tra quyền **ở server** cho **mọi** request; truy vấn luôn kèm điều kiện chủ sở hữu (`WHERE id = ? AND owner_id = :sessionUser`); lấy danh tính từ phiên, không từ tham số client. |
| Thiếu kiểm tra ở một vài endpoint | **Deny by default** (mặc định từ chối, chỉ mở khi có luật cho phép); tập trung logic phân quyền vào một tầng chung (middleware/repository) thay vì từng handler — đúng hướng tech design todo-app (4 lớp, `TaskRepository(ownerId)`, Row-Level Security). |
| Trang admin ẩn / chỉ chặn ở client | API admin kiểm tra role ở server; guard phía client chỉ là trải nghiệm người dùng, không phải bảo mật. |
| Lộ sự tồn tại tài nguyên | Trả 404 giống hệt cho "không tồn tại" và "không thuộc bạn" (BR-G1 todo-app). |
| SSRF | Allow-list đích đến; chặn địa chỉ nội bộ/metadata; không trả nguyên phản hồi từ server đích cho người dùng. |
| Mật khẩu yếu | Độ dài tối thiểu theo NIST 800-63B-4, chặn mật khẩu phổ biến/đã lộ, bắt đổi mật khẩu mặc định, MFA cho admin. |
| Brute force | Giới hạn tốc độ (rate limiting), khóa tạm theo tài khoản (todo-app A-04), cảnh báo (A09). |
| Phiên | Token ngẫu nhiên đủ dài, hết hạn, thu hồi khi đăng xuất; cookie `HttpOnly; Secure; SameSite`. |

Test case kiểm tra lại (regression) mẫu cho IDOR: *"Đăng nhập user A, gọi `GET /rest/basket/{bid của B}` → kỳ vọng 401/403/404, body không chứa sản phẩm của B; gọi `GET /rest/basket/{bid của A}` → 200."*

## 5. Lỗi thường gặp
- **Chỉ test bằng một tài khoản** → không bao giờ thấy được IDOR.
- **Chỉ kiểm tra mã HTTP**: server trả 200 với body rỗng hoặc 403 nhưng body vẫn chứa dữ liệu — phải kiểm tra **cả body**.
- **Cho rằng ID khó đoán (UUID) là đủ an toàn** — UUID vẫn có thể lộ qua log, link chia sẻ, API khác.
- **Coi nút bị ẩn trên UI là "đã chặn"**.
- **Nhầm 401 và 403**: 401 = chưa xác thực / token không hợp lệ; 403 = đã biết bạn là ai nhưng không cho phép.
- **Tự ý brute force** form đăng nhập trên môi trường dự án khi không có scope — có thể khóa tài khoản thật, ảnh hưởng người khác.

## 6. Tóm tắt
- Authentication = bạn là ai (A07); Authorization = bạn được làm gì (A01).
- IDOR/BOLA: server tin ID từ client mà không kiểm tra chủ sở hữu → sửa bằng kiểm tra ở server, deny by default.
- Giấu URL admin, chặn ở client đều **không phải** kiểm soát truy cập.
- SSRF đã gộp vào A01:2025 — dấu hiệu: trường nhập mà server dùng để tự gửi request.
- A07: mật khẩu yếu/mặc định, không chống brute force, phiên quản lý sai.
- QA phát hiện bằng hai tài khoản + ma trận phân quyền + kiểm tra cả body; tấn công tự động là việc của đội security trong scope.

## 7. Tự kiểm tra nhanh
1. Token hợp lệ của A gọi `GET /api/orders/99` (đơn của B) và nhận 200 kèm dữ liệu. Hạng mục OWASP 2025 nào? Tên gọi riêng của lỗi?
2. Người dùng thường mở được `/admin/users` bằng cách gõ URL dù menu không có link. Là horizontal hay vertical privilege escalation?
3. Tính năng "nhập URL để server tải ảnh về" có rủi ro gì? Thuộc hạng mục nào trong bản 2025?
4. Vì sao kiểm tra `role === 'admin'` trong Angular guard không bảo vệ được trang admin?
5. Viết một test case (1–2 dòng) kiểm tra rằng đăng xuất làm vô hiệu token.

<details><summary>Đáp án gợi ý</summary>

1. A01:2025 Broken Access Control — IDOR/BOLA.
2. Vertical (người dùng thường → chức năng admin), dạng forced browsing/BFLA.
3. SSRF — server bị lợi dụng gọi vào mạng nội bộ; A01:2025.
4. Code chạy trên trình duyệt do người dùng kiểm soát, có thể bị bỏ qua; dữ liệu/chức năng admin phải được server kiểm tra.
5. "Đăng nhập lấy token T, đăng xuất, gọi `GET /api/auth/me` với T → kỳ vọng 401."
</details>

## Tham khảo
- OWASP Top 10:2025 — A01 Broken Access Control: https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/
- OWASP Top 10:2025 — A07 Authentication Failures: https://owasp.org/Top10/2025/A07_2025-Authentication_Failures/
- OWASP Cheat Sheet — Authorization: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
- OWASP Cheat Sheet — Insecure Direct Object Reference Prevention: https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
- OWASP Cheat Sheet — Authentication: https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- OWASP Cheat Sheet — Session Management: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- OWASP Cheat Sheet — SSRF Prevention: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- NIST SP 800-63B-4 (2025), mục mật khẩu: https://pages.nist.gov/800-63-4/sp800-63b.html
- Juice Shop v20.5.0 — mã nguồn `routes/basket.ts`, `frontend/src/app/app.guard.ts`: https://github.com/juice-shop/juice-shop/tree/v20.5.0
- Dự án nội bộ: `projects/todo-app/01-requirements/prd.md` (BR-G1, A-02, A-04), `projects/todo-app/04-qa/test-cases/TC-ISO-003.md`, `projects/todo-app/02-design/tech-design.md`

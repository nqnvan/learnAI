# SEC-101-LAB02 — Lời giải (dành cho giảng viên)

> Áp dụng cho **OWASP Juice Shop `v20.5.0`** tại `127.0.0.1:3000`. Đã đối chiếu với mã nguồn tag `v20.5.0` (`routes/login.ts`, `frontend/src/app/search-result/search-result.component.ts`, `frontend/src/app/Services/product.service.ts`, `data/static/challenges.yml`). **Chưa chạy thử trên container thật** (máy soạn không có Docker) — SME `qa-security` nên chạy lại khi review. Phần mô phỏng SQLi/encoding bằng Python/Node trong L03 **đã chạy thử**.

## Nhiệm vụ 1 — Thăm dò form đăng nhập
- Request: `POST /rest/user/login`, `Content-Type: application/json`, body `{"email":"test@local.test","password":"x"}` → **401**, body `Invalid email or password.`
- Email `'` → câu SQL `... WHERE email = ''' AND password = '...' ...` sai cú pháp → Sequelize ném lỗi → `next(error)` → **500**; trang lỗi của Juice Shop hiển thị thông điệp kiểu `SQLITE_ERROR: ...` (nội dung chính xác có thể khác — chấp nhận mọi mô tả "lộ lỗi DB").
- Dấu hiệu chấp nhận: "Chỉ thêm một dấu nháy mà server chuyển từ 401 sang 500 và lộ lỗi SQL → email được ghép trực tiếp vào câu SQL."
- Có thể đồng thời giải **Error Handling** (★1) — ghi nhận, sẽ phân tích ở LAB03.

## Nhiệm vụ 2 — Login Admin (★2, `loginAdminChallenge`, A05:2025)
- Email: `' OR 1=1--`, password: `x` (bất kỳ).
  ```http
  POST /rest/user/login HTTP/1.1
  Host: localhost:3000
  Content-Type: application/json

  {"email":"' OR 1=1--","password":"x"}
  ```
  → 200, `{"authentication":{"token":"<token>","bid":<n>,"umail":"admin@juice-sh.op"}}`. Menu Account hiển thị `admin@juice-sh.op`.
- Câu SQL thực thi:
  ```sql
  SELECT * FROM Users WHERE email = '' OR 1=1--' AND password = '<md5>' AND deletedAt IS NULL
  ```
  `plain: true` → lấy dòng đầu tiên = user id 1 = admin. Server đánh dấu challenge khi user đăng nhập có `id === users.admin.id` (`verifyPostLoginChallenges`).
- Payload thứ hai (đích danh): email `admin@juice-sh.op'--` → `WHERE email = 'admin@juice-sh.op'--' AND password = ...` → phần kiểm tra mật khẩu bị chú thích hóa. Chạy được vì không cần điều kiện `OR`; chỉ cần cắt bỏ phần còn lại của câu.
- Lưu ý chấm: lưu ý `deletedAt IS NULL` cũng bị chú thích → payload nhắm đích danh có thể đăng nhập cả tài khoản đã xóa mềm (kiến thức thêm, không bắt buộc).

**Nguyên nhân gốc**: `routes/login.ts` dùng `models.sequelize.query` với template string ghép trực tiếp `req.body.email` vào SQL → dữ liệu đầu vào thành một phần cú pháp SQL. **A05:2025 Injection** (SQL injection).

**Đề xuất fix mẫu** (chấp nhận nếu đúng nguyên tắc):
- Dùng truy vấn tham số hóa: `sequelize.query('... WHERE email = $email AND password = $password AND deletedAt IS NULL', { bind: { email, password: hash } , ...})`, hoặc tốt hơn dùng API ORM: `UserModel.findOne({ where: { email, password: security.hash(password) } })`.
- Lớp phụ: validate email theo định dạng (allow-list), không trả lỗi DB ra client (trang lỗi chung + log nội bộ), tài khoản DB quyền tối thiểu.
- Lớp phụ cho chính kịch bản này: băm mật khẩu bằng bcrypt/argon2 và so sánh trong code thay vì so sánh trong SQL (liên quan A04:2025 — MD5 hiện tại là băm yếu).
- **Không chấp nhận làm biện pháp chính**: "lọc dấu nháy/`OR`/`--`" — blacklist dễ bị vòng và làm hỏng dữ liệu hợp lệ (`o'brien@...`).

**Test case kiểm tra lại mẫu**:
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `POST /rest/user/login` email `' OR 1=1--`, password `x` | 401, không có `token` |
| 2 | Email `admin@juice-sh.op'--`, password `x` | 401 |
| 3 | Email `'`, password `x` | 401 (hoặc 400), **không** 500, body không chứa `SQLITE`/`SQL`/stack trace |
| 4 | Email/password đúng của một user test (đối chứng) | 200, đúng user |

## Nhiệm vụ 3 — DOM XSS (★1, `localXssChallenge`, A05:2025)
1. Bấm biểu tượng kính lúp, nhập `<b>qa-marker</b>` → dòng "Search Results - **qa-marker**" in đậm → HTML được render (nghi ngờ XSS). Inspect thấy phần tử `<b>` thật trong DOM.
2. Nhập `<iframe src="javascript:alert(`xss`)">` → Enter → hộp thoại `xss` → challenge đánh dấu. URL tương ứng: `http://localhost:3000/#/search?q=<iframe src="javascript:alert(`xss`)">` (trình duyệt tự mã hóa URL).
3. Network: request `GET /rest/products/search?q=` gửi `q` **rỗng**; payload nằm sau `#` (fragment) → **không bao giờ gửi lên server**. Trình duyệt tự đọc `q` từ fragment và chèn vào DOM → DOM-based XSS. Server log không thấy payload.
   - Cơ chế đánh dấu challenge: frontend gửi sự kiện websocket `verifyLocalXssChallenge` kèm giá trị `q` để server kiểm tra (chỉ phục vụ trò chơi, không liên quan lỗ hổng).

**Nguyên nhân gốc**: `search-result.component.ts` lấy `queryParams.q` từ URL và gọi `this.sanitizer.bypassSecurityTrustHtml(queryParam)`, rồi template render giá trị đó dưới dạng HTML (`[innerHTML]`) → tắt cơ chế sanitize mặc định của Angular trên dữ liệu người dùng kiểm soát. **A05:2025 Injection** (DOM XSS).

**Đề xuất fix mẫu**:
- Bỏ `bypassSecurityTrustHtml`; hiển thị từ khóa bằng interpolation `{{ searchValue }}` (Angular tự escape) hoặc `textContent`.
- Nếu thực sự cần HTML: để Angular sanitize mặc định / dùng sanitizer đã kiểm chứng (DOMPurify), không bypass.
- Lớp phụ: CSP không cho `javascript:` URL/inline script; lint rule cấm `bypassSecurityTrust*` trên dữ liệu người dùng; không lưu token trong `localStorage` (giảm tác động nếu XSS xảy ra).

**Test case kiểm tra lại mẫu**:
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tìm kiếm `<b>qa-marker</b>` | Hiển thị nguyên văn `<b>qa-marker</b>`; DOM không có phần tử `<b>` mới (text node) |
| 2 | Mở `#/search?q=<iframe src="javascript:alert(`xss`)">` | Không có hộp thoại; không có `<iframe>` trong DOM; từ khóa hiển thị dạng chữ |
| 3 | Mở `#/search?q=<img src=x onerror=alert(1)>` | Không có hộp thoại; không có `<img>` được sinh ra |
| 4 | Tìm `apple` (đối chứng) | Kết quả lọc đúng sản phẩm chứa "apple" |

## Nhiệm vụ 4 — Bonus Payload (★1, `xssBonusChallenge`, tùy chọn)
- Copy payload `<iframe width="100%" height="166" ... src="https://w.soundcloud.com/player/?url=...tracks/771984076...">` từ mô tả challenge trên Score Board, dán vào ô tìm kiếm → trình phát SoundCloud hiện ra → challenge đánh dấu.
- Cùng nguyên nhân gốc và fix như DOM XSS. Ý nghĩa: XSS cho phép chèn nội dung tùy ý (ví dụ iframe giả mạo form đăng nhập), không chỉ `alert`.

## Rubric chấm (gợi ý)
| Tiêu chí | Đạt | Chưa đạt |
|---|---|---|
| Môi trường | Container mới, `127.0.0.1` | — |
| Thăm dò (Nhiệm vụ 1) | So sánh 401 vs 500, nêu lộ lỗi SQL | Bỏ qua |
| LO-3 | Login Admin + DOM XSS có bước tái hiện + request/response; giải thích fragment `#` | Chỉ ảnh chụp; giải Login Admin bằng mật khẩu đoán (không phải SQLi) |
| LO-4 | Nguyên nhân gốc chỉ đúng chỗ ghép chuỗi / `bypassSecurityTrustHtml`; fix = parameterized query / output encoding; test case có kỳ vọng âm tính và đối chứng | Fix là blacklist ký tự hoặc "validate ở frontend"; thiếu test case |
| Ranh giới | Không tool tự động, chỉ localhost | Vi phạm → không đạt lab |

Lỗi thường gặp khi chấm:
- Gọi DOM XSS là "reflected" — chấp nhận một phần nếu giải thích đúng luồng dữ liệu; nhấn mạnh điểm khác biệt: payload không rời trình duyệt.
- Phân loại XSS vào hạng mục riêng (như bản 2017 A07 XSS) → nhắc: từ 2021 và trong 2025, XSS thuộc **Injection (A05:2025)**.
- Test case chỉ kiểm tra "không có alert" mà không Inspect DOM → kỳ vọng chưa đủ chặt.

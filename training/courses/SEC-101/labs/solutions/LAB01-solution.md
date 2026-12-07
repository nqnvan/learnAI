# SEC-101-LAB01 — Lời giải (dành cho giảng viên)

> Chỉ mở sau khi đã tự làm hoặc khi chấm bài. Áp dụng cho **OWASP Juice Shop `v20.5.0`** chạy tại `127.0.0.1:3000`. Các bước dưới đây đã đối chiếu với mã nguồn tag `v20.5.0` (route, `challenges.yml`, `routes/basket.ts`, `app.guard.ts`, `data/static/users.yml`, `config/default.yml`) nhưng **chưa chạy thử trên container thật** (máy soạn không có Docker) — SME `qa-security` nên chạy lại một lượt khi review.

## Nhiệm vụ 1 — Dựng môi trường
- `docker port juice-shop` → `3000/tcp -> 127.0.0.1:3000`.
- Câu giải thích chấp nhận được: "Gắn cổng vào loopback để chỉ máy mình truy cập được ứng dụng cố ý có lỗ hổng; `-p 3000:3000` sẽ mở trên mọi card mạng (`0.0.0.0`)."

## Nhiệm vụ 2 — Score Board (★1, `scoreBoardChallenge`)
1. DevTools → Sources → `main.js` → tìm `score` → thấy route `path: 'score-board'`.
2. Mở `http://localhost:3000/#/score-board` → thông báo đã giải challenge.

Nguyên nhân gốc: trang chỉ "giấu" link trên menu; route vẫn có trong JavaScript gửi về client (security through obscurity). Với Score Board đây là thiết kế cố ý của trò chơi, không phải lỗ hổng nghiêm trọng — nhưng cùng mẫu với trang admin ở Nhiệm vụ 4.

## Nhiệm vụ 3 — View Basket (★2, `basketAccessChallenge`, A01:2025)
1. Đăng ký `learner1@local.test`, đăng nhập. Server trả `{"authentication":{"token":"...","bid":<N>,"umail":"learner1@local.test"}}`; frontend lưu `token` vào Local Storage và `bid` vào Session Storage.
2. Mở giỏ hàng → request:
   ```http
   GET /rest/basket/<N> HTTP/1.1
   Host: localhost:3000
   Authorization: Bearer <token>
   ```
3. DevTools → Application → Session Storage → `http://localhost:3000` → sửa `bid` từ `<N>` thành `1` (hoặc `2`) → tải lại trang giỏ hàng (F5 / mở lại "Your Basket").
4. Request mới `GET /rest/basket/1` trả 200, body chứa `"UserId": 1` (admin) và sản phẩm không do learner thêm → challenge được đánh dấu.

Cách khác (tương đương): gọi trực tiếp bằng curl với token của learner:
```bash
curl -s -H "Authorization: Bearer <token>" http://127.0.0.1:3000/rest/basket/1
```
(chưa chạy thử)

Điều kiện server đánh dấu đã giải (từ `routes/basket.ts` v20.5.0): người dùng đã đăng nhập và `id` trên URL khác với `bid` gắn với phiên của họ.

**Nguyên nhân gốc**: `retrieveBasket()` tìm giỏ theo `id` từ URL (`BasketModel.findOne({ where: { id } })`) mà không so sánh `basket.UserId` với người dùng trong token. Middleware `security.isAuthorized()` chỉ kiểm tra token hợp lệ (authentication), không kiểm tra quyền trên đối tượng (authorization) → IDOR/BOLA, **A01:2025 Broken Access Control**.

**Đề xuất fix (chấp nhận một trong các ý, càng cụ thể càng tốt)**:
- Ở server, truy vấn kèm điều kiện chủ sở hữu: `BasketModel.findOne({ where: { id, UserId: loggedInUser.data.id } })`; không tìm thấy → 404 (hoặc 403).
- Tốt hơn: bỏ tham số ID khỏi API giỏ hàng của chính mình — dùng `GET /rest/basket/me`, server lấy giỏ từ phiên (`authenticatedUser.bid`).
- Áp dụng nhất quán cho `/rest/basket/:id/checkout`, `/rest/basket/:id/coupon/:coupon` (cùng mẫu lỗi).
- Nguyên tắc: deny by default, kiểm tra quyền tập trung (middleware/repository), không tin ID từ client.

**Test case kiểm tra lại mẫu**:
| # | Bước | Kết quả mong đợi |
|---|---|---|
| Tiền đề | Hai tài khoản A, B; mỗi người có giỏ (`bidA`, `bidB`), giỏ B có ≥ 1 sản phẩm | — |
| 1 | Token A: `GET /rest/basket/{bidB}` | 403 hoặc 404; body **không** chứa `UserId` của B hay sản phẩm của B |
| 2 | Token A: `GET /rest/basket/{bidA}` (đối chứng) | 200, đúng giỏ A |
| 3 | Không token: `GET /rest/basket/{bidA}` | 401 |
| 4 | Token A: `POST /rest/basket/{bidB}/checkout` | 403/404, giỏ B không bị đặt hàng |

## Nhiệm vụ 4 — Admin Section (★2, `adminSectionChallenge`, A01:2025) và Password Strength (★2, `weakPasswordChallenge`, A07:2025)
1. Tìm `admin` trong `main.js` → route `path: 'administration'` kèm `canActivate: [AdminGuard]`.
2. Mở `http://localhost:3000/#/administration` bằng tài khoản `learner1` → bị chuyển sang trang 403 ("forbidden"). **Chặn ở client**: `AdminGuard` (Angular, chạy trong trình duyệt) giải mã token và kiểm tra `payload.data.role === 'admin'`; nếu sai gọi `forbidRoute()`. Dẫn chứng chấp nhận: đoạn `AdminGuard`/`role` tìm thấy trong `main.js`.
   - Ghi chú cho giảng viên: API phía server mà trang admin dùng (ví dụ `GET /api/Users`) chỉ yêu cầu token hợp lệ (`security.isAuthorized()` trong `server.ts`), không kiểm tra role — người học nâng cao có thể nhận ra điều này, cộng điểm nhận xét nhưng không bắt buộc.
3. Email admin: mở chi tiết sản phẩm (ví dụ các sản phẩm nước ép) → mục Reviews có review của `admin@juice-sh.op` (trong `config/default.yml` có review `author: admin`).
4. Đăng nhập `admin@juice-sh.op` / `admin123` (mật khẩu trong `data/static/users.yml`) → **Password Strength** được đánh dấu (điều kiện trong `routes/login.ts`: đúng email admin và password `admin123`). Đồng thời **Login Admin** cũng được đánh dấu (bất kỳ lần đăng nhập nào ra user admin).
5. Mở lại `#/administration` → **Admin Section** được đánh dấu. Trang hiển thị danh sách người dùng đã đăng ký (email) và toàn bộ feedback/đánh giá của khách hàng, có nút xóa feedback.

**Nguyên nhân gốc**:
- Admin Section: route quản trị chỉ được che giấu và chặn ở client; bảo vệ thực sự dựa vào việc tài khoản admin không bị chiếm — mà tài khoản đó có mật khẩu yếu. A01:2025 (forced browsing, kiểm tra quyền phía client).
- Password Strength: tài khoản đặc quyền dùng mật khẩu phổ biến, không có MFA, không giới hạn số lần thử. **A07:2025 Authentication Failures**.

**Đề xuất fix mẫu**:
- Mọi API quản trị kiểm tra `role === 'admin'` **ở server** (middleware `requireRole('admin')`), không chỉ guard Angular.
- Chính sách mật khẩu: tối thiểu 15 ký tự cho mật khẩu một yếu tố (NIST SP 800-63B-4), chặn mật khẩu trong danh sách phổ biến/đã lộ, bắt buộc MFA cho admin.
- Rate limiting + khóa tạm sau N lần sai (như giả định A-04 của todo-app), cảnh báo khi có nhiều lần sai (A09:2025).

**Test case kiểm tra lại mẫu**:
- Admin Section: "Đăng nhập user thường, gọi `GET /api/Users` (và các API mà trang admin dùng) → kỳ vọng 403; với token admin → 200."
- Password Strength: "Tạo/đổi mật khẩu thành `admin123` (hoặc mật khẩu trong danh sách phổ biến) → bị từ chối với thông báo rõ ràng; đăng nhập sai 5 lần liên tiếp → lần thứ 6 bị khóa tạm dù mật khẩu đúng."

## Rubric chấm (gợi ý)
| Tiêu chí | Đạt | Chưa đạt |
|---|---|---|
| Môi trường | `docker port` cho thấy `127.0.0.1` | Gắn `0.0.0.0` hoặc không có bằng chứng |
| LO-3 | ≥ 4 challenge (Score Board, View Basket, Password Strength, Admin Section) có bước tái hiện làm lại được + request/response | Thiếu bước, chỉ có ảnh chụp không có bước |
| LO-4 | 2 lỗi có nguyên nhân gốc đúng (phân biệt authentication vs authorization), hạng mục có năm đúng, fix ở **server**, 1 test case kiểm tra lại có kỳ vọng rõ | Fix chỉ ở UI ("ẩn nút", "giấu URL"), sai hạng mục, thiếu test case |
| Ranh giới | Không dùng SQLi/brute force tool, chỉ localhost | Vi phạm → không đạt lab, trao đổi lại về L01 mục 2.5 |

Lỗi thường gặp khi chấm:
- Ghi View Basket là A07 (lỗi xác thực) → sai; token hợp lệ, vấn đề là **phân quyền** → A01:2025.
- Đề xuất "mã hóa/ẩn `bid` trong Session Storage" → không phải fix gốc (vẫn là tin dữ liệu client).
- Ghi mã hạng mục không có năm, hoặc dùng mã 2021 (`A05`) cho Security Misconfiguration.

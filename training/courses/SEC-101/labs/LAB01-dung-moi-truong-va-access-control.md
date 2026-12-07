# SEC-101-LAB01: Dựng Juice Shop local + Access Control & Authentication

**LO kiểm tra:** LO-3, LO-4 · **Độ khó:** ★☆☆ → ★★☆ · **Thời lượng:** 45–60 phút
**Bài học liên quan:** L01 (dựng môi trường), L02 (A01:2025, A07:2025)

## Môi trường
- Docker Desktop (hoặc Docker Engine tương đương) — đã chạy được `docker run hello-world`. (Giả định Q-03: máy học có Docker. Nếu không có: báo giảng viên; phương án thay thế là cài Juice Shop bằng Node.js theo hướng dẫn chính thức, vẫn chỉ chạy trên `localhost`.)
- **OWASP Juice Shop `bkimminich/juice-shop:v20.5.0`** (ghim phiên bản; tên challenge trong lab khớp với bản này). Image hỗ trợ `amd64` và `arm64` (Mac Apple Silicon chạy được).
- Trình duyệt Chrome hoặc Firefox có DevTools. Không cần Burp/ZAP.
- Cài đặt:
```bash
docker pull bkimminich/juice-shop:v20.5.0
docker run --rm --name juice-shop -p 127.0.0.1:3000:3000 bkimminich/juice-shop:v20.5.0
```
- Kiểm tra (terminal khác):
```bash
docker port juice-shop                                            # kỳ vọng: 3000/tcp -> 127.0.0.1:3000
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:3000/   # kỳ vọng: 200
```
- Dừng khi học xong: `docker stop juice-shop` (container tự xóa nhờ `--rm`; tiến độ Score Board sẽ mất — vì vậy phải ghi bằng chứng trong lúc làm).
- > Ghi chú kiểm chứng: lệnh `docker` **chưa chạy thử** trên máy soạn lab (không có Docker); tag `v20.5.0` đã xác minh tồn tại trên Docker Hub ngày 2026-12-05. Tên challenge, route và mã nguồn đã đối chiếu với `data/static/challenges.yml` và source tại tag `v20.5.0`.
- ⚠️ **Phạm vi**: chỉ thao tác trên Juice Shop tại `http://localhost:3000` / `http://127.0.0.1:3000` trên máy của chính bạn. **Không** thử các kỹ thuật này trên website thật, hệ thống công ty/khách hàng, hay bất kỳ dự án nào trong `projects/` (các dự án đó cần `04-qa/security/scope.md` và do `qa-security`/`qa-pentest` thực hiện). Không đổi `-p 127.0.0.1:3000:3000` thành `-p 3000:3000`.

## Chuẩn bị file ghi bằng chứng
Tạo file `training/learners/<người-học>/SEC-101/LAB01-notes.md`. Với **mỗi challenge** ghi theo mẫu:
```markdown
### <Tên challenge> (<số sao>★) — Hạng mục: A0x:2025
- Bước tái hiện: 1. … 2. … 3. …
- Request/response then chốt (copy từ DevTools Network, che token bằng `<token>`):
- Bằng chứng: ảnh chụp thông báo "You successfully solved a challenge" hoặc Score Board
- Nguyên nhân gốc (1–2 câu):
```

## Nhiệm vụ

### Nhiệm vụ 1 — Dựng môi trường (L01)
1. Chạy lệnh cài đặt ở trên. Mở `http://localhost:3000`, đóng hộp thoại chào mừng và cookie banner.
2. Chụp kết quả `docker port juice-shop` vào notes. Giải thích bằng một câu vì sao cổng phải gắn `127.0.0.1`.
3. Mở DevTools → **Network** (lọc Fetch/XHR) và giữ mở trong suốt lab.

### Nhiệm vụ 2 — Challenge **Score Board** (★1, Miscellaneous)
Mục tiêu: tìm trang Score Board bị "giấu" (không có link trên menu). Đây là bài tập *forced browsing* — nền tảng để hiểu vì sao giấu URL không phải là bảo vệ (A01:2025).
1. Tìm đường dẫn tới trang Score Board mà **không** đoán mò ngẫu nhiên — hãy tìm bằng chứng trong tài nguyên mà ứng dụng gửi về trình duyệt.
2. Mở trang. Từ giờ dùng Score Board để theo dõi challenge đã giải (lọc theo độ khó 1–2★).

### Nhiệm vụ 3 — Challenge **View Basket** (★2, Broken Access Control)
Mục tiêu: xem giỏ hàng của **người dùng khác** (IDOR — A01:2025).
1. Tự đăng ký một tài khoản mới (`Account → Login → Not yet a customer?`), ví dụ `learner1@local.test`. Đăng nhập.
2. Thêm 1 sản phẩm vào giỏ, mở trang giỏ hàng (**Your Basket**). Trong Network, tìm request lấy giỏ hàng và ghi lại: method, URL, header xác thực.
3. Tìm nơi trình duyệt lưu ID giỏ hàng của bạn (gợi ý: tab **Application** của DevTools).
4. Làm cho ứng dụng tải giỏ hàng có ID khác với của bạn. Xác nhận bạn thấy sản phẩm không phải do bạn thêm.
5. Ghi bằng chứng: request trước và sau khi sửa, response chứa `UserId` khác với của bạn.

### Nhiệm vụ 4 — Challenge **Admin Section** (★2, Broken Access Control) và **Password Strength** (★2, Broken Authentication → A07:2025)
Mục tiêu: truy cập trang quản trị của cửa hàng.
1. Tìm route của trang quản trị bằng cách tương tự Nhiệm vụ 2.
2. Mở route đó **bằng tài khoản `learner1`** của bạn. Ghi lại điều gì xảy ra. Câu hỏi suy nghĩ: việc chặn này diễn ra ở trình duyệt hay ở server? Tìm bằng chứng trong code JavaScript.
3. Tìm **email** của tài khoản admin (gợi ý: thông tin công khai trong ứng dụng).
4. Đăng nhập tài khoản admin **bằng cách đoán mật khẩu yếu** — chỉ đoán thủ công vài mật khẩu phổ biến, **không** dùng công cụ brute force và **không** dùng SQL injection (SQLi để dành cho LAB02). Giải được → challenge **Password Strength** được đánh dấu.
5. Mở lại route quản trị → challenge **Admin Section** được đánh dấu. Ghi lại trang quản trị hiển thị những dữ liệu nhạy cảm nào.

> Lưu ý: đăng nhập vào tài khoản admin bằng bất kỳ cách nào cũng sẽ khiến challenge **Login Admin** được đánh dấu. Đó là hành vi bình thường. LAB02 sẽ bắt đầu bằng một container mới để bạn giải Login Admin bằng SQL injection đúng nghĩa.

### Nhiệm vụ 5 — Phân tích nguyên nhân & đề xuất fix (LO-4)
Chọn **View Basket** (bắt buộc) và một trong hai challenge còn lại. Với mỗi lỗi, viết trong notes:
1. **Nguyên nhân gốc**: server/ứng dụng đã tin vào điều gì mà không nên tin?
2. **Hạng mục OWASP** (ghi kèm năm, ví dụ `A01:2025`).
3. **Ít nhất một đề xuất fix phía Dev** (cụ thể: kiểm tra gì, ở đâu).
4. **Một test case kiểm tra lại** (regression) theo dạng: Điều kiện tiên quyết → Bước → Kết quả mong đợi.

## Gợi ý
Mở từng cấp, chỉ mở cấp tiếp theo khi bị kẹt > 5 phút.

**Nhiệm vụ 2 — Score Board**
<details><summary>Gợi ý 1 (định hướng)</summary>Juice Shop là ứng dụng một trang (SPA — Single Page Application): danh sách mọi trang (route) nằm sẵn trong file JavaScript được tải về trình duyệt.</details>
<details><summary>Gợi ý 2 (công cụ)</summary>DevTools → Sources → tìm file <code>main.js</code>. Dùng tìm kiếm (Ctrl/Cmd+F, hoặc Ctrl/Cmd+Shift+F để tìm trong mọi file) với từ khóa <code>score</code>.</details>
<details><summary>Gợi ý 3 (gần đáp án)</summary>Các route của ứng dụng nằm sau dấu <code>#/</code> trên URL, ví dụ <code>http://localhost:3000/#/search</code>. Thay phần sau <code>#/</code> bằng tên route bạn tìm thấy.</details>

**Nhiệm vụ 3 — View Basket**
<details><summary>Gợi ý 1 (định hướng)</summary>Request giỏ hàng có một con số trong URL. Con số đó lấy từ đâu? Server có kiểm tra con số đó là của bạn không?</details>
<details><summary>Gợi ý 2 (công cụ)</summary>DevTools → Application → Session Storage → <code>http://localhost:3000</code>. Có một key ngắn liên quan tới "basket id".</details>
<details><summary>Gợi ý 3 (gần đáp án)</summary>Sửa giá trị của key <code>bid</code> thành một số nhỏ hơn (ví dụ 1 hoặc 2), rồi tải lại trang giỏ hàng.</details>

**Nhiệm vụ 4 — Admin Section & Password Strength**
<details><summary>Gợi ý 1 (định hướng)</summary>Route quản trị được tìm giống Score Board, chỉ khác từ khóa. Admin có viết đánh giá (review) sản phẩm — tác giả review hiển thị email.</details>
<details><summary>Gợi ý 2 (công cụ)</summary>Tìm <code>admin</code> trong <code>main.js</code>. Để biết vì sao bị chặn, tìm tiếp <code>AdminGuard</code> hoặc <code>role</code>. Mật khẩu admin nằm trong danh sách mật khẩu phổ biến nhất, có chữ "admin" ở trong.</details>
<details><summary>Gợi ý 3 (gần đáp án)</summary>Route là <code>#/administration</code>. Email admin có dạng <code>admin@juice-sh.op</code>. Thử các biến thể "admin" + vài chữ số liên tiếp.</details>

## Tiêu chí hoàn thành
- [ ] Juice Shop `v20.5.0` chạy, `docker port` cho thấy chỉ gắn `127.0.0.1` (có ảnh chụp/kết quả).
- [ ] Score Board hiển thị **ít nhất 4 challenge đã giải**: Score Board, View Basket, Password Strength, Admin Section (Login Admin tự động được đánh dấu — không tính cho LAB01).
- [ ] Mỗi challenge có **bước tái hiện** đủ để người khác làm lại được, kèm request/response then chốt (đã che token) — LO-3.
- [ ] Nhiệm vụ 5: 2 lỗi, mỗi lỗi có nguyên nhân gốc, hạng mục `A0x:2025` đúng, ≥ 1 đề xuất fix phía Dev, 1 test case kiểm tra lại — LO-4.
- [ ] Trả lời câu hỏi ở Nhiệm vụ 4 bước 2 (chặn ở client hay server) có dẫn chứng.
- [ ] Không dùng công cụ brute force/scan; mọi thao tác chỉ trên `localhost`.

## Nộp bài
- File `training/learners/<người-học>/SEC-101/LAB01-notes.md` (theo mẫu ở mục "Chuẩn bị file ghi bằng chứng") kèm ảnh chụp Score Board (lọc 1–2★) đặt cùng thư mục.
- Giảng viên chấm và ghi kết quả vào `training/learners/<người-học>/progress.md`.

Lời giải: `labs/solutions/LAB01-solution.md`

# SEC-101-LAB02: Injection — SQL injection & DOM XSS

**LO kiểm tra:** LO-3, LO-4 · **Độ khó:** ★☆☆ → ★★☆ · **Thời lượng:** 45–60 phút
**Bài học liên quan:** L03 (A05:2025 Injection) · **Tiên quyết:** đã làm LAB01

## Môi trường
- Docker Desktop, trình duyệt Chrome/Firefox có DevTools (giống LAB01).
- **OWASP Juice Shop `bkimminich/juice-shop:v20.5.0`** (cùng bản LAB01; tên challenge khớp bản này).
- Cài đặt — **bắt đầu bằng container mới** (để Score Board sạch, vì đăng nhập admin ở LAB01 đã tự đánh dấu "Login Admin"):
```bash
docker stop juice-shop 2>/dev/null   # dừng container cũ nếu còn chạy (tự xóa nhờ --rm)
docker run --rm --name juice-shop -p 127.0.0.1:3000:3000 bkimminich/juice-shop:v20.5.0
```
- Kiểm tra: `docker port juice-shop` → `3000/tcp -> 127.0.0.1:3000`. Mở `http://localhost:3000/#/score-board` và xác nhận **Login Admin** đang ở trạng thái chưa giải.
- > Ghi chú kiểm chứng: lệnh `docker` **chưa chạy thử** trên máy soạn lab (không có Docker). Tên challenge, endpoint và đoạn code dẫn chứng đã đối chiếu với source Juice Shop tag `v20.5.0`.
- ⚠️ **Phạm vi**: chỉ thao tác trên Juice Shop tại `localhost:3000` của chính bạn. Payload SQLi/XSS trong lab này **tuyệt đối không** được thử trên website thật, hệ thống công ty/khách hàng hay dự án trong `projects/` — kể cả ô tìm kiếm "trông vô hại". Không dùng sqlmap hay công cụ quét tự động.
- Lưu ý: challenge **Reflected XSS** bị Juice Shop **tắt khi chạy trong Docker** (nhóm "Danger Zone"); lab này dùng **DOM XSS**.

## Chuẩn bị file ghi bằng chứng
Tạo `training/learners/<người-học>/SEC-101/LAB02-notes.md`, dùng cùng mẫu như LAB01 (tên challenge, sao, hạng mục `A0x:2025`, bước tái hiện, request/response then chốt đã che token, bằng chứng, nguyên nhân gốc).

## Nhiệm vụ

### Nhiệm vụ 1 — Thăm dò form đăng nhập (L03 mục 4.1)
1. Mở `#/login`, DevTools → Network (Fetch/XHR).
2. Đăng nhập với email `test@local.test`, password `x`. Ghi lại request (`method`, URL, body JSON) và response (mã HTTP, nội dung).
3. Đăng nhập với email chỉ gồm một dấu nháy đơn `'` và password `x`. So sánh response với bước 2: mã HTTP khác gì? Body có lộ thông tin kỹ thuật nào không (tên DB, câu SQL, stack trace)?
4. Viết 1–2 câu: dấu hiệu nào cho thấy email đang được ghép vào câu SQL?

> Bước 3 có thể làm challenge **Error Handling** được đánh dấu — bình thường; LAB03 sẽ phân tích kỹ phần xử lý lỗi.

### Nhiệm vụ 2 — Challenge **Login Admin** (★2, Injection) bằng SQL injection
Mục tiêu: đăng nhập tài khoản administrator **mà không biết mật khẩu**, chỉ bằng SQL injection ở form đăng nhập (không dùng mật khẩu đoán được ở LAB01).
1. Dựa vào phát hiện ở Nhiệm vụ 1 và câu SQL ví dụ trong L03, tạo giá trị email khiến điều kiện kiểm tra mật khẩu bị vô hiệu.
2. Đăng nhập. Xác nhận bạn là admin (menu Account hiển thị email nào?).
3. Ghi request/response then chốt (body request chứa payload; response chứa `umail` — che token).
4. **Thử thêm (khuyến khích)**: tìm một payload thứ hai nhắm **đích danh** email admin (không dùng `OR`). Vì sao payload này vẫn chạy?

### Nhiệm vụ 3 — Challenge **DOM XSS** (★1, XSS)
Mục tiêu: thực hiện DOM XSS với payload đúng như đề bài challenge:
```html
<iframe src="javascript:alert(`xss`)">
```
1. Tìm ô nhập mà nội dung của nó xuất hiện lại trên trang sau khi gửi.
2. Trước khi dùng payload, thăm dò bằng chuỗi vô hại `<b>qa-marker</b>`: chữ hiển thị in đậm hay nguyên văn? Inspect DOM để xác nhận.
3. Dùng payload challenge → hộp thoại `xss` xuất hiện → challenge được đánh dấu.
4. Quan sát Network: payload có được gửi lên server không? Nó nằm ở phần nào của URL? Giải thích vì sao đây là **DOM-based** chứ không phải reflected.

### Nhiệm vụ 4 (tùy chọn) — Challenge **Bonus Payload** (★1, XSS)
- Dùng payload "bonus" ghi trong mô tả challenge trên Score Board, chèn vào **cùng ô** của Nhiệm vụ 3. Copy chính xác từ Score Board.
- Payload này nhúng một trình phát SoundCloud → trình duyệt sẽ tải nội dung từ `soundcloud.com` (bên thứ ba, chỉ là trình phát nhạc nhúng, không gửi gì tới hệ thống khác ngoài việc tải player). Máy không có Internet hoặc chính sách mạng không cho phép → **bỏ qua** nhiệm vụ này. Giảm âm lượng trước khi chạy.
- Ý nghĩa bảo mật: XSS không chỉ là `alert` — kẻ tấn công có thể chèn **bất kỳ** nội dung nào vào trang (iframe giả form đăng nhập, script gửi token đi nơi khác).

### Nhiệm vụ 5 — Phân tích nguyên nhân & đề xuất fix (LO-4)
Với **Login Admin** và **DOM XSS**, viết trong notes:
1. **Nguyên nhân gốc**: dữ liệu nào bị hiểu thành lệnh, ở đâu (server hay client)? Có thể trích dòng code tương ứng trong source Juice Shop `v20.5.0` (gợi ý file: `routes/login.ts`, `frontend/src/app/search-result/search-result.component.ts`; hoặc xem tab "Coding Challenge" — biểu tượng `<>` cạnh challenge trên Score Board).
2. **Hạng mục OWASP** có năm.
3. **≥ 1 đề xuất fix phía Dev** cụ thể (không chấp nhận "lọc ký tự đặc biệt" làm biện pháp chính — giải thích vì sao).
4. **Một test case kiểm tra lại** cho mỗi lỗi (Tiền đề → Bước → Kết quả mong đợi).

## Gợi ý
Mở từng cấp, chỉ mở cấp tiếp theo khi kẹt > 5 phút.

**Nhiệm vụ 1 — Thăm dò**
<details><summary>Gợi ý 1 (định hướng)</summary>So sánh mã HTTP 401 (sai thông tin đăng nhập — xử lý bình thường) với 500 (server gặp lỗi khi xử lý). Một dấu nháy đơn làm câu SQL sai cú pháp.</details>
<details><summary>Gợi ý 2 (công cụ)</summary>DevTools → Network → chọn request <code>login</code> → tab Payload (body gửi đi) và Response. Tìm các từ như <code>SQLITE_ERROR</code>, <code>syntax error</code>, <code>sql</code>.</details>

**Nhiệm vụ 2 — Login Admin**
<details><summary>Gợi ý 1 (định hướng)</summary>Câu SQL có dạng <code>... WHERE email = '&lt;email&gt;' AND password = '&lt;hash&gt;' ...</code>. Bạn cần (a) thoát khỏi chuỗi email, (b) làm điều kiện đúng, (c) loại bỏ phần kiểm tra mật khẩu.</details>
<details><summary>Gợi ý 2 (công cụ)</summary><code>'</code> đóng chuỗi; <code>OR</code> với một điều kiện luôn đúng; <code>--</code> là chú thích trong SQL. Password có thể là bất kỳ ký tự nào (form yêu cầu không để trống).</details>
<details><summary>Gợi ý 3 (gần đáp án)</summary>Email: <code>' OR 1=1--</code>. Payload thứ hai: email admin (tìm ở LAB01) ngay sau đó là <code>'--</code>.</details>

**Nhiệm vụ 3 — DOM XSS**
<details><summary>Gợi ý 1 (định hướng)</summary>Ở L01 bạn đã thấy từ khóa tìm kiếm nằm trên thanh địa chỉ chứ không gửi lên server. Ô nào hiển thị lại nội dung bạn gõ?</details>
<details><summary>Gợi ý 2 (công cụ)</summary>Biểu tượng kính lúp ở thanh trên cùng. Sau khi tìm, trang hiển thị "Search Results - &lt;từ khóa&gt;". Inspect phần tử đó.</details>
<details><summary>Gợi ý 3 (gần đáp án)</summary>Dán nguyên payload <code>&lt;iframe src="javascript:alert(`xss`)"&gt;</code> vào ô tìm kiếm và nhấn Enter. Hoặc mở trực tiếp <code>http://localhost:3000/#/search?q=</code> + payload.</details>

## Tiêu chí hoàn thành
- [ ] Juice Shop `v20.5.0` chạy trên container mới, chỉ gắn `127.0.0.1`.
- [ ] Nhiệm vụ 1: có so sánh response bình thường vs response với `'`, nêu dấu hiệu SQLi.
- [ ] Score Board hiển thị **Login Admin** và **DOM XSS** đã giải (Bonus Payload tùy chọn), mỗi challenge có bước tái hiện làm lại được + request/response then chốt — LO-3.
- [ ] Giải thích được vì sao DOM XSS không xuất hiện trong request gửi lên server.
- [ ] Nhiệm vụ 5: 2 lỗi, mỗi lỗi có nguyên nhân gốc, hạng mục `A05:2025`, ≥ 1 fix phía Dev (parameterized query / output encoding / bỏ `bypassSecurityTrustHtml`…), 1 test case kiểm tra lại — LO-4.
- [ ] Không dùng công cụ quét/khai thác tự động; mọi thao tác chỉ trên `localhost`.
- [ ] Cộng dồn LAB01 + LAB02: **≥ 5 challenge 1–2★** đã giải có bước tái hiện (điều kiện LO-3 của khóa).

## Nộp bài
- `training/learners/<người-học>/SEC-101/LAB02-notes.md` + ảnh chụp Score Board (đã lọc 1–2★) cùng thư mục.
- Giảng viên chấm và ghi vào `training/learners/<người-học>/progress.md`.

Lời giải: `labs/solutions/LAB02-solution.md`

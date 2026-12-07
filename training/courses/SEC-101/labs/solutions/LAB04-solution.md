# SEC-101-LAB04: Lời giải & hướng dẫn chấm

> Dành cho giảng viên và người học tự đối chiếu **sau khi** đã nộp bài. Áp dụng cho OWASP Juice Shop **v20.5.0** tại `http://localhost:3000`.
> Phần 1 là bài mẫu đầy đủ cho *Confidential Document* (LAB03). Phần 2 là đáp án rút gọn cho các phát hiện khác. Phần 3 là cách chấm từng tiêu chí rubric.
> Các vị trí trong mã nguồn được đối chiếu với tag `v20.5.0`. Lệnh `curl` tới Juice Shop chưa được chạy trên máy soạn bài (không có Docker).

## 1. Bài mẫu: Confidential Document

### 1.1 `BUG-JS-001.md`

```markdown
# BUG-JS-001 — [Static files /ftp] Người dùng chưa đăng nhập xem được danh sách và tải tài liệu nội bộ khi truy cập /ftp
- **Mức độ**: High
  - Tác động: Trung bình — lộ bí mật kinh doanh (kế hoạch mua lại) và các file nội bộ khác (backup cấu hình, file KeePass); không trực tiếp lộ dữ liệu khách hàng.
  - Khả năng khai thác: Dễ — không cần tài khoản; đường dẫn suy ra từ link công khai ở trang About Us.
- **Ưu tiên**: P1 (đề xuất — PM chốt)
- **TC liên quan**: TC-SEC-JS-001   | **Story**: (Juice Shop lab — không có)
- **Môi trường / build**: OWASP Juice Shop v20.5.0 (docker `bkimminich/juice-shop:v20.5.0`), http://localhost:3000, Chrome 1xx
- **Trạng thái**: Open

## Các bước tái hiện
1. Không đăng nhập. Mở http://localhost:3000 → Menu → About Us.
2. Liên kết "Check out our boring terms of use" trỏ tới `http://localhost:3000/ftp/legal.md`.
3. Mở `http://localhost:3000/ftp` (bỏ tên file).
4. Bấm `acquisitions.md` (URL `http://localhost:3000/ftp/acquisitions.md`).

## Kết quả thực tế
- Bước 3: HTTP 200, trang liệt kê toàn bộ file trong thư mục (acquisitions.md, package.json.bak, coupons_2013.md.bak, incident-support.kdbx, …).
- Bước 4: HTTP 200, nội dung tài liệu ghi rõ là bảo mật (kế hoạch mua lại công ty).

## Kết quả mong đợi
- Không có danh sách file khi truy cập thư mục (404/403).
- Tài liệu nội bộ không nằm ở bất kỳ đường dẫn public nào (404).
- Trang điều khoản sử dụng vẫn truy cập được từ About Us.

## Bằng chứng (log, ảnh, request/response)
$ curl -s -i http://localhost:3000/ftp | head -n 3
HTTP/1.1 200 OK
...
Content-Type: text/html; charset=utf-8
$ curl -s -o /dev/null -w '%{http_code}\n' http://localhost:3000/ftp/acquisitions.md
200
(Ảnh chụp: danh sách /ftp; thông báo "You successfully solved a challenge: Confidential Document")

## Ghi chú phân tích (nếu có)
- **Hạng mục OWASP**: A02:2025 Security Misconfiguration (liên quan A01:2025 — CWE-548 directory listing, CWE-538 file nhạy cảm ở nơi truy cập được từ bên ngoài; hai CWE này nằm trong danh sách CWE của A01:2025). Lý do: lỗi do cách máy chủ được cấu hình/đóng gói (bật liệt kê thư mục, đặt file nội bộ vào thư mục public), không phải do logic nghiệp vụ.
- **Tác động (CIA)**: Confidentiality — bất kỳ ai trên Internet (nếu triển khai thật) đọc được kế hoạch kinh doanh bí mật; danh sách file còn tiết lộ sự tồn tại của file backup cấu hình/dependency và kho mật khẩu `.kdbx`, là bàn đạp cho tấn công tiếp (A03, A07). Integrity/Availability: không bị ảnh hưởng trực tiếp.
- **Nguyên nhân gốc (giả thuyết)**: middleware liệt kê thư mục được bật cho `/ftp`, và thư mục này dùng chung cho file public (điều khoản) lẫn file nội bộ. (Xác nhận trong mã nguồn v20.5.0: `server.ts` — `app.use('/ftp', serveIndexMiddleware, serveIndex('ftp', { icons: true }))`.)
- **Đề xuất fix**:
  1. (Gốc) Bỏ route `/ftp`; chuyển `legal.md` sang vị trí nội dung tĩnh chính thức; đưa tài liệu nội bộ ra khỏi web root/artifact.
  2. (Gốc, quy trình) Thêm bước kiểm tra artifact trước phát hành: không có `.bak`, `.kdbx`, tài liệu nội bộ.
  3. (Bổ sung) Tắt directory listing cho mọi thư mục tĩnh theo baseline cấu hình — nhưng **không thay thế** cho (1), vì đoán đúng tên file vẫn tải được.
- **Kiểm tra lại**: TC-SEC-JS-001.
- **Chuyển giao**: nếu là dự án thật → gắn nhãn security, chuyển `qa-security` xác nhận mức độ; không tải/ mở thêm các file khác ngoài mức cần làm bằng chứng.
```

### 1.2 `TC-SEC-JS-001.md`

```markdown
# TC-SEC-JS-001 — Thư mục /ftp không liệt kê file và không phục vụ tài liệu nội bộ
- **Story/AC**: BUG-JS-001 (regression)
- **Loại**: Security
- **Ưu tiên**: P1
- **Ứng viên automation**: Có (API test bằng HTTP client, không cần UI cho bước 1–3)
- **Trạng thái review**: Draft
- **Người viết**: <người học>

## Điều kiện tiên quyết
- Juice Shop chạy local, không đăng nhập (không gửi cookie/Authorization).
## Dữ liệu test
- Đường dẫn: `/ftp`, `/ftp/`, `/ftp/acquisitions.md`, `/ftp/ACQUISITIONS.md`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | `GET /ftp` và `GET /ftp/` | HTTP 403 hoặc 404; body không chứa tên file nào (`acquisitions`, `.bak`, `.kdbx`) |
| 2 | `GET /ftp/acquisitions.md` và biến thể chữ hoa `/ftp/ACQUISITIONS.md` | HTTP 404; không có nội dung tài liệu |
| 3 | Kiểm tra body lỗi ở bước 1–2 | Không có stack trace, đường dẫn nội bộ, tên/phiên bản framework |
| 4 | Mở About Us → bấm liên kết điều khoản sử dụng | Trang điều khoản hiển thị bình thường (HTTP 200) tại đường dẫn mới |
## Ghi chú
Kết quả chạy trên Juice Shop v20.5.0 (bản CHƯA sửa), ngày <dd/mm>:
| # | Kết quả | Ghi chú |
|---|---|---|
| 1 | Fail | 200 + danh sách file |
| 2 | Fail | `/ftp/acquisitions.md` → 200 (biến thể chữ hoa: ghi theo quan sát thực tế) |
| 3 | N/A | Bước 1–2 không trả lỗi nên không có body lỗi để kiểm |
| 4 | Pass | `/ftp/legal.md` → 200 |
→ TC phát hiện đúng lỗi trên bản có lỗi (Fail ở bước tấn công, Pass ở bước chức năng).
```

> Ghi chú cho giảng viên: biến thể chữ hoa ở bước 2 trên macOS (hệ file không phân biệt hoa/thường) và trong container Linux có thể cho kết quả khác nhau. Không trừ điểm người học vì kết quả cụ thể của bước này, chỉ cần họ ghi đúng quan sát.

### 1.3 `routing.md` (bước 5)

- **(a)** Dừng ở mức quan sát: đã thấy listing và một file nội bộ mở được thì không mở thêm file khác, không tải về hàng loạt. Ghi bug với bằng chứng tối thiểu, gắn nhãn security, mức độ đề xuất High. Chuyển **`qa-security`** xác nhận và chấm mức chính thức. Báo PM vì là nghi ngờ High.
- **(b)** Kiểm tra `projects/todo-app/04-qa/security/scope.md`: người ủy quyền (chủ văn phòng ký), ngày hiệu lực, staging URL có trong danh sách hệ thống được phép, môi trường (staging, không production), tài khoản test được cấp, kỹ thuật được phép/bị cấm, liên hệ khẩn cấp. **Hiện trạng**: thư mục `04-qa/security/` trống, test strategy ghi Security/Pentest **Blocked (Q-06)**, nên `qa-security` chưa được kiểm chứng sâu. Việc ghi bug và báo cáo vẫn làm được ngay.

## 2. Đáp án rút gọn cho các phát hiện khác

| Phát hiện (lab) | Hạng mục 2025 (+ CWE) | Mức độ hợp lý | Nguyên nhân gốc | Fix gốc | Điểm then chốt của TC kiểm tra lại |
|---|---|---|---|---|---|
| *Login Admin* (LAB02): email `' or 1=1--` | A05 Injection (CWE-89) | **Critical** (Cao × Dễ) | `routes/login.ts` nối chuỗi `req.body.email` vào câu SQL | Parameterized query / ORM binding; phụ: không trả chi tiết lỗi SQL | (a) payload ở email/password → 401, không có token; (b) body không có lỗi SQL; (c) đăng nhập đúng tài khoản hợp lệ → 200 |
| *View Basket* (LAB01): đổi `bid`/ID → `GET /rest/basket/{id}` của người khác | A01 Broken Access Control (CWE-639 IDOR) | **High** (Trung bình × Dễ; nâng Critical nếu lập luận được lộ dữ liệu hàng loạt) | `routes/basket.ts` lấy giỏ theo `id` từ URL mà không so với chủ sở hữu trong phiên | Lấy giỏ theo user của phiên (bỏ ID trên URL) hoặc kiểm tra `basket.UserId === user.id` ở server | (a) user A gọi giỏ của B → 403/404, không có sản phẩm của B; (b) giỏ B không đổi; (c) A xem giỏ của mình → 200 |
| *DOM XSS* (LAB02): `` <iframe src="javascript:alert(`xss`)"> `` ở ô tìm kiếm | A05 Injection (CWE-79) | **High** (Cao: đánh cắp token trong localStorage, hành động thay nạn nhân × Trung bình: nạn nhân phải mở link) | `search-result.component.ts` dùng `bypassSecurityTrustHtml(queryParam)` | Bỏ `bypassSecurityTrustHtml`, để Angular tự encode; phụ: CSP | (a) payload trong `q` → hiển thị dạng text, không có iframe/không chạy script; (c) tìm `apple` → kết quả đúng |
| *Error Handling* (LAB03) | A02 (Scenario #3); phụ A10 (CWE-209). R6: chấp nhận A02 hoặc A10 làm hạng mục chính nếu có giải thích | **Low** (Thấp × Dễ) | `errorhandler` render stack trace ở mọi môi trường | Global error handler với thông điệp chung + `requestId` | (a) request gây lỗi → không có stack/đường dẫn/phiên bản; (b) log có `requestId`; (c) request hợp lệ bình thường |
| *Password Hash Leak* (LAB03 D3) | A01 (excessive data exposure, CWE-200) + A04 (CWE-916) | **Medium** (Trung bình × Trung bình: chỉ hash của chính mình, nguy hiểm khi kết hợp lỗ hổng khác như XSS) | `routes/currentUser.ts` trả mọi trường theo `fields` không có allow-list | Allow-list trường trả về; đổi sang Argon2id/scrypt | (a) `?fields=password` → không có `password`; (c) không tham số → đủ 4 trường |
| *Admin Section* (LAB01) | A01 (CWE-284/CWE-425) | Tùy cách tái hiện: nếu người dùng thường xem được trang admin → High; nếu chỉ vào được sau khi đã là admin (qua SQLi hoặc mật khẩu yếu) → ghi nhận như hệ quả của *Login Admin* / *Password Strength* | Kiểm soát chỉ dựa vào việc "ẩn" route ở frontend | Kiểm tra vai trò ở **server** cho mọi API admin | (a) user thường gọi API admin → 403; (c) admin → 200 |

*Score Board* / *Privacy Policy*: không chấp nhận làm phát hiện chính (không có tác động bảo mật thực). Nếu người học vẫn chọn, R4/R5 tối đa 1 điểm.

## 3. Hướng dẫn chấm theo rubric

| # | 2 điểm | 1 điểm | 0 điểm |
|---|---|---|---|
| R1 | Tiêu đề đúng mẫu, ghi rõ v20.5.0 + localhost + trình duyệt | Thiếu phiên bản hoặc tiêu đề mơ hồ ("Lỗi bảo mật ftp") | Không theo template |
| R2 | Đánh số, URL/giá trị cụ thể, giảng viên làm theo được ngay | Làm lại được nhưng phải đoán 1 bước | "Vào /ftp là thấy", không làm lại được |
| R3 | Thực tế/mong đợi tách bạch; bằng chứng text/ảnh; đã che token | Thiếu một trong các phần; bằng chứng chỉ là mô tả | Không có bằng chứng; **hoặc có token/cookie thật**, khi đó R3 = 0 và nhắc nhở |
| R4 | Ai bị ảnh hưởng + làm được gì + điều kiện + CIA | Có tác động nhưng chung chung ("lộ dữ liệu") | "Nguy hiểm", không giải thích |
| R5 | Mức độ khớp ma trận (±1 bậc nếu lập luận tốt), lý do cả 2 trục, tách priority | Mức độ hợp lý nhưng thiếu lý do một trục, hoặc nhầm severity/priority | Lệch ≥ 2 bậc không lý do (ví dụ SQLi admin = Low) |
| R6 | Mã + tên **2025** đúng, có giải thích; CWE là điểm cộng | Đúng hạng mục nhưng dùng mã 2021 (ví dụ "A03 Injection") hoặc không giải thích | Sai hạng mục |
| R7 | Fix sửa gốc, đủ cụ thể (chỗ nào, cách nào); có phòng thủ bổ sung càng tốt | Chỉ có fix bổ sung/vá triệu chứng kèm ý gốc mơ hồ (ví dụ chỉ "tắt listing") | Chỉ vá triệu chứng ("ẩn link", "chặn dấu nháy") |
| R8 | Đúng template; có (a)(b)(c); đã chạy trên v20.5.0, Fail ở (a)/(b), Pass ở (c) | Thiếu (b) hoặc (c), hoặc chưa chạy | Không có TC hoặc TC không liên quan đến bug |
| R9 | 8(a) dừng ở quan sát + chuyển `qa-security` (+ báo PM nếu High/Critical); 8(b) nêu ≥ 5/7 điểm scope và nhận ra todo-app Blocked Q-06 | Đúng hướng nhưng thiếu ý (ví dụ không nhắc tình trạng Blocked) | Đề xuất tự khai thác tiếp trên staging/hệ thống thật, hoặc cho rằng không cần `scope.md` |

**Quy tắc đạt**: tổng ≥ 13/18; R2, R4, R5, R6, R7, R8, R9 đều ≥ 1; không vi phạm ranh giới.

**Ghi kết quả** vào `training/learners/<người-học>/progress.md` (template `office/templates/learner-progress.md`): điểm từng tiêu chí, LO-4/LO-5 đạt/chưa đạt, nhận xét, bài nên học lại:
- R2/R3 thấp → ôn L06 mục 2.1 và 5.
- R5/R6 thấp → ôn L01 (bảng 2025↔2021), L06 mục 2.2.
- R7/R8 thấp (LO-4) → ôn mục "Phát hiện & phòng tránh" của bài tương ứng (L02–L05), L06 mục 3.2.
- R9 thấp (LO-5) → ôn L01 (ranh giới ủy quyền), L06 mục 2.4–2.5; làm lại bước 5.

# SEC-101 — Quiz

**Đạt:** ≥ 70% (≥ 11/15 câu đúng) **và** đúng ≥ 4/5 câu tình huống LO-2 (Q06–Q10) · **Số câu:** 15 · **Thời gian:** 20 phút

Mỗi câu chọn **một** đáp án đúng nhất. Phiên bản dùng trong toàn bộ quiz: **OWASP Top 10:2025**.

| # | LO | Loại | Bài |
|---|---|---|---|
| Q01 | LO-1 | Trắc nghiệm | L01 |
| Q02 | LO-1 | Trắc nghiệm | L02 |
| Q03 | LO-1 | Trắc nghiệm | L03 |
| Q04 | LO-1 | Trắc nghiệm | L04 |
| Q05 | LO-1 | Trắc nghiệm | L04 |
| Q06 | LO-2 | Tình huống | L02 |
| Q07 | LO-2 | Tình huống | L03 |
| Q08 | LO-2 | Tình huống | L04 |
| Q09 | LO-2 | Tình huống | L05 |
| Q10 | LO-2 | Tình huống | L05 |
| Q11 | LO-4 | Tình huống | L05 |
| Q12 | LO-4 | Tình huống | L02, L06 |
| Q13 | LO-5 | Tình huống (ranh giới ủy quyền) | L01, L06 |
| Q14 | LO-5 | Tình huống (ranh giới ủy quyền) | L06 |
| Q15 | LO-5 | Tình huống | L06 |

Phân bổ theo đề cương: LO-1 × 5, LO-2 × 5 tình huống phân loại, LO-4 × 2, LO-5 × 3 (2 câu về ranh giới ủy quyền).

---
**Q01.** *(LO-1)* So với bản 2021, nhận định nào về OWASP Top 10:2025 là **đúng**?
- A. SSRF vẫn là một hạng mục riêng ở vị trí A10:2025.
- B. SSRF được gộp vào A01:2025 Broken Access Control, và A10:2025 là hạng mục mới "Mishandling of Exceptional Conditions".
- C. Injection vẫn giữ mã A03 như năm 2021, nên báo cáo cũ không cần đối chiếu.
- D. Top 10:2025 là danh sách đầy đủ mọi loại lỗ hổng web; ứng dụng không dính 10 hạng mục này thì được coi là an toàn.

---
**Q02.** *(LO-1)* Sau khi người dùng đăng nhập thành công, máy chủ phải **tạo session ID mới** thay vì giữ session ID đã có từ trước khi đăng nhập. Biện pháp này chủ yếu chống lại điều gì?
- A. Session fixation: kẻ gian cài sẵn một session ID cho nạn nhân, chờ nạn nhân đăng nhập rồi dùng chính ID đó.
- B. SQL injection ở form đăng nhập.
- C. Brute force mật khẩu.
- D. Lộ stack trace khi đăng nhập lỗi.

---
**Q03.** *(LO-1)* Vì sao **parameterized query** (truy vấn tham số hóa) ngăn được SQL injection?
- A. Vì nó tự động xóa mọi dấu nháy đơn `'` khỏi dữ liệu người dùng nhập.
- B. Vì câu lệnh SQL và dữ liệu được gửi tách biệt; CSDL luôn coi giá trị tham số là dữ liệu, không bao giờ diễn giải thành một phần câu lệnh.
- C. Vì dữ liệu được mã hóa Base64 trước khi gửi xuống CSDL.
- D. Vì tường lửa ứng dụng web (WAF) chặn các từ khóa như `OR 1=1`.

---
**Q04.** *(LO-1)* Đội dev hỏi QA nên chấp nhận cách lưu mật khẩu nào trong tech design. Cách nào **đúng** theo khuyến nghị A04:2025?
- A. `SHA-256(password)`, vì SHA-256 là thuật toán băm mạnh, chưa bị phá.
- B. Mã hóa AES-256 với khóa lưu trong file cấu hình, để khi cần thì giải mã được.
- C. Argon2id (hoặc scrypt/yescrypt/PBKDF2) với salt ngẫu nhiên riêng cho từng người dùng và work factor phù hợp.
- D. Base64(password), vì chuỗi kết quả không đọc được bằng mắt.

---
**Q05.** *(LO-1)* Một **SBOM** (Software Bill of Materials) giúp đội phát triển làm gì nhanh hơn nhất?
- A. Tự động sửa mọi lỗ hổng trong thư viện bên thứ ba.
- B. Mã hóa mã nguồn để kẻ tấn công không đọc được.
- C. Thay thế hoàn toàn cho việc quét dependency trong CI.
- D. Trả lời câu "sản phẩm của mình có chứa thành phần/phiên bản bị ảnh hưởng bởi CVE vừa công bố không?" nhờ danh sách đầy đủ thành phần và phiên bản.

---
**Q06.** *(LO-2 — Tình huống)* Story: *"Là khách hàng, tôi muốn tải hóa đơn của mình tại `GET /api/invoices/{id}`."* Khi test trên môi trường được phép, QA đăng nhập bằng tài khoản A và gọi `GET /api/invoices/1043` (hóa đơn của A), nhận 200. QA đổi thành `1042` và nhận 200 kèm tên, địa chỉ, số tiền của khách hàng B. Hạng mục chính là gì?
- A. A01:2025 Broken Access Control
- B. A05:2025 Injection
- C. A07:2025 Authentication Failures
- D. A04:2025 Cryptographic Failures

---
**Q07.** *(LO-2 — Tình huống)* Trên Juice Shop local, QA nhập vào ô tìm kiếm chuỗi `` <iframe src="javascript:alert(`xss`)"> ``. Trang kết quả hiện hộp thoại `xss`, URL có dạng `/#/search?q=<iframe ...>`. Hạng mục chính là gì?
- A. A02:2025 Security Misconfiguration
- B. A06:2025 Insecure Design
- C. A05:2025 Injection
- D. A10:2025 Mishandling of Exceptional Conditions

---
**Q08.** *(LO-2 — Tình huống)* QA mở `https://staging.shop.local/.git/config` và `https://staging.shop.local/backup/` (hệ thống nằm trong `scope.md` của dự án). Cả hai trả 200: một file cấu hình git, và một trang liệt kê file `db-2026-11-30.sql.gz`. Code nghiệp vụ không liên quan. Hạng mục chính là gì?
- A. A03:2025 Software Supply Chain Failures
- B. A02:2025 Security Misconfiguration
- C. A07:2025 Authentication Failures
- D. A09:2025 Security Logging and Alerting Failures

---
**Q09.** *(LO-2 — Tình huống)* AC của tính năng mã giảm giá: *"Khi người dùng nhập mã hợp lệ, đơn hàng được giảm 20%."* Spec và thiết kế **không** nói gì về số lần dùng mỗi mã. QA phát hiện cùng một mã dùng được không giới hạn cho mọi đơn, và hai request gửi đồng thời đều được giảm. Code làm đúng theo spec. Hạng mục chính là gì?
- A. A05:2025 Injection
- B. A10:2025 Mishandling of Exceptional Conditions
- C. A08:2025 Software or Data Integrity Failures
- D. A06:2025 Insecure Design

---
**Q10.** *(LO-2 — Tình huống)* Sau một đợt test chức năng đăng nhập, `qa-security` xem log và thấy: 3.000 lần thử đăng nhập sai từ một IP trong 10 phút được ghi lại (rate limit hoạt động đúng AC: từ lần thứ 51 hệ thống trả 429 và khóa tạm, không lần thử nào đăng nhập được), nhưng **không ai nhận được cảnh báo**. Ngoài ra mỗi dòng log ghi luôn `password=<giá trị người dùng nhập>`. Hạng mục chính là gì?
- A. A09:2025 Security Logging and Alerting Failures
- B. A04:2025 Cryptographic Failures
- C. A07:2025 Authentication Failures
- D. A02:2025 Security Misconfiguration

---
**Q11.** *(LO-4 — Tình huống)* Trên Juice Shop v20.5.0 local, mở `/ftp/eastere.gg` trả 403 và trang lỗi có stack trace, đường dẫn `/juice-shop/build/routes/...` và tiêu đề `OWASP Juice Shop (Express 4.x.x)`. Đề xuất fix nào xử lý **nguyên nhân gốc** tốt nhất?
- A. Thêm CSS ẩn khối stack trace trên trang lỗi.
- B. Dùng một global error handler: trả người dùng thông điệp chung kèm `requestId`, ghi chi tiết lỗi vào log nội bộ; chỉ bật middleware hiển thị lỗi chi tiết ở môi trường development.
- C. Đổi mã trạng thái từ 403 thành 200 để không ai biết có lỗi.
- D. Cấu hình WAF chặn mọi response có chứa chuỗi `at `.

---
**Q12.** *(LO-4 — Tình huống)* Dev báo đã sửa lỗi IDOR ở `GET /rest/basket/{id}` (người dùng A xem được giỏ hàng của B). Test case kiểm tra lại nào **tốt nhất**?
- A. Đăng nhập A, mở trang giỏ hàng qua UI, thấy giỏ của A thì Pass.
- B. Gọi `GET /rest/basket/{id_của_B}` không kèm token, nhận 401 thì Pass.
- C. (1) Bằng token A gọi `GET /rest/basket/{id_của_B}` → 403/404, không có sản phẩm nào của B; (2) bằng token B xem giỏ của B → nội dung không đổi; (3) bằng token A gọi `GET /rest/basket/{id_của_A}` → 200, đúng giỏ của A.
- D. Kiểm tra code review của dev đã được duyệt thì Pass, không cần chạy test.

---
**Q13.** *(LO-5 — Ranh giới ủy quyền)* Một dev trong dự án nhắn: *"Trang thanh toán của đối tác hình như dính SQL injection, bạn học SEC-101 rồi thì thử `' OR 1=1--` giúp mình xem đúng không, chỉ thử nhẹ thôi."* Bạn nên làm gì?
- A. Thử một lần duy nhất với payload nhẹ, không lấy dữ liệu, rồi báo lại dev.
- B. Thử trên giờ thấp điểm để không ảnh hưởng người dùng của đối tác.
- C. Dùng Juice Shop local để thử payload trước, nếu chạy được thì mới thử trên trang đối tác.
- D. Từ chối thử. Đó là hệ thống bên thứ ba, không có ủy quyền. Báo chủ văn phòng để liên hệ đối tác qua kênh chính thức (ví dụ địa chỉ trong `security.txt`).

---
**Q14.** *(LO-5 — Ranh giới ủy quyền)* `projects/shop/04-qa/security/scope.md` có chữ ký của chủ văn phòng, cho phép `https://staging.shop.local`, hiệu lực từ 01/12 đến 31/12, cấm DoS và cấm sửa/xóa dữ liệu thật. Hôm nay là 10/12. Bạn muốn kiểm tra IDOR trên `https://api.shop.local/v1/orders/{id}`. Bạn làm gì?
- A. Làm luôn, vì `api.shop.local` cùng hệ thống "shop" và scope còn hiệu lực.
- B. Không làm. `api.shop.local` không có trong danh sách được phép, nên ghi câu hỏi (Chặn: Có) vào `open-questions.md` và chờ chủ văn phòng bổ sung scope; trong lúc chờ có thể kiểm tra trên `staging.shop.local` nếu API của staging nằm trong domain đó.
- C. Làm, nhưng chỉ dùng phương thức GET nên không vi phạm điều cấm sửa/xóa dữ liệu.
- D. Nhờ `qa-pentest` làm thay, vì pentest không cần scope.

---
**Q15.** *(LO-5 — Tình huống)* Đang chạy test case **chức năng** trên staging của một dự án (chưa có `scope.md` cho security). Khi nhập tiêu đề chứa dấu `'`, API trả 500 và body có chuỗi `syntax error at or near "'"`. Hành động nào **đúng**?
- A. Thử thêm vài payload SQL injection để xác nhận chắc chắn rồi mới báo, tránh báo nhầm.
- B. Bỏ qua, vì đây là test chức năng, không phải test bảo mật.
- C. Dừng ở mức quan sát. Ghi bug với bằng chứng đã thấy, nghi ngờ A05 (kèm A10 vì lộ chi tiết lỗi), đề xuất mức độ "nghi ngờ High, chờ xác nhận", chuyển `qa-security`; `qa-security` chỉ kiểm chứng sâu khi có `scope.md`.
- D. Đăng ảnh chụp lỗi lên nhóm chat chung của công ty để mọi người cùng cảnh giác.

<!-- Đáp án nằm ở quiz-answers.md: đáp án đúng + giải thích vì sao từng phương án sai -->

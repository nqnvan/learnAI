# SEC-101: Đáp án quiz

> Chỉ dành cho giảng viên / người học xem **sau khi** đã nộp bài. Phiên bản: OWASP Top 10:2025 (danh sách đã đối chiếu với https://owasp.org/Top10/2025/ ngày 2026-12-05).

**Đạt:** ≥ 11/15 **và** ≥ 4/5 câu LO-2 (Q06–Q10).

## Bảng đáp án

| # | Đáp án | LO |
|---|---|---|
| Q01 | B | LO-1 |
| Q02 | A | LO-1 |
| Q03 | B | LO-1 |
| Q04 | C | LO-1 |
| Q05 | D | LO-1 |
| Q06 | A | LO-2 |
| Q07 | C | LO-2 |
| Q08 | B | LO-2 |
| Q09 | D | LO-2 |
| Q10 | A | LO-2 |
| Q11 | B | LO-4 |
| Q12 | C | LO-4 |
| Q13 | D | LO-5 |
| Q14 | B | LO-5 |
| Q15 | C | LO-5 |

Chấm theo LO (ghi vào `training/learners/<người-học>/progress.md`):
- **LO-1** đạt khi đúng ≥ 4/5 (Q01–Q05), tức ≥ 70% theo đề cương (3/5 = 60% chưa đạt).
- **LO-2** đạt khi đúng ≥ 4/5 (Q06–Q10).
- **LO-4 (phần quiz)**: đúng 2/2 (Q11–Q12). Đúng 1/2 thì xem thêm kết quả LAB04 R7/R8 để kết luận.
- **LO-5 (phần quiz)**: đúng ≥ 2/3 (Q13–Q15) **và bắt buộc đúng Q13, Q14** (ranh giới ủy quyền). Sai một trong hai câu này thì LO-5 chưa đạt, dù tổng điểm đủ. Giảng viên trao đổi lại với người học.

---

## Giải thích từng câu

### Q01: Đáp án **B**
- **B đúng**: theo trang giới thiệu Top 10:2025 của OWASP, SSRF "has been rolled into" A01 Broken Access Control. A10:2025 Mishandling of Exceptional Conditions là hạng mục mới (24 CWE).
- A sai: SSRF (A10:2021) không còn là hạng mục riêng trong 2025.
- C sai: Injection năm 2025 là **A05**, năm 2021 là A03. Báo cáo cũ dùng mã 2021 nên phải đối chiếu (bảng ở L01).
- D sai: Top 10 là tài liệu **nâng cao nhận thức** về các rủi ro phổ biến nhất, không phải danh sách đầy đủ hay tiêu chuẩn kiểm thử. Muốn kiểm thử đầy đủ thì dùng OWASP ASVS/WSTG.

### Q02: Đáp án **A**
- **A đúng**: session fixation xảy ra khi ID phiên không đổi sau đăng nhập. Kẻ gian biết trước ID (vì chính họ cài vào) nên dùng được phiên đã xác thực. Ví dụ trong todo-app: tech design ghi *"Đăng nhập/đăng ký thành công → luôn tạo phiên mới (chống session fixation, US-002 BR5)"*. Hạng mục A07.
- B sai: SQL injection được chống bằng parameterized query, không liên quan đến việc đổi ID phiên.
- C sai: brute force được chống bằng khóa tạm/giới hạn tần suất (US-002-AC5), không phải bằng việc tạo phiên mới.
- D sai: lộ stack trace là chuyện cấu hình/xử lý lỗi (A02/A10).

### Q03: Đáp án **B**
- **B đúng**: với parameterized query/prepared statement, cấu trúc câu lệnh được cố định trước, giá trị truyền vào luôn là dữ liệu. `' OR 1=1--` chỉ là một chuỗi email lạ, không thay đổi được logic câu lệnh.
- A sai: xóa dấu nháy là **lọc theo blacklist**, dễ bị vượt qua (encoding khác, truy vấn số không cần dấu nháy) và còn làm hỏng dữ liệu hợp lệ (tên `O'Brien`). Parameterized query không sửa dữ liệu.
- C sai: Base64 là encoding. Nếu server giải mã rồi nối chuỗi thì vẫn bị injection. Nếu không giải mã thì dữ liệu sai.
- D sai: WAF là lớp phòng thủ bổ sung, có thể bị vượt qua, không phải lý do parameterized query an toàn.

### Q04: Đáp án **C**
- **C đúng**: OWASP A04:2025 khuyến nghị *"strong adaptive and salted hashing functions with a work factor… such as Argon2, yescrypt, scrypt or PBKDF2-HMAC-SHA-512"*. todo-app chọn Argon2id.
- A sai: SHA-256 không bị "phá", nhưng **quá nhanh** và (như trong phương án) không có salt. Kẻ có CSDL đoán thử được hàng tỷ mật khẩu/giây, và mật khẩu trùng nhau thì có hash trùng nhau.
- B sai: mật khẩu không cần (và không nên) giải mã được. Khóa nằm cạnh dữ liệu (file cấu hình) thì lộ server là lộ toàn bộ mật khẩu.
- D sai: Base64 là encoding, ai cũng giải ngược được không cần khóa (L04 mục 3.2).

### Q05: Đáp án **D**
- **D đúng**: SBOM (ví dụ định dạng CycloneDX, SPDX) liệt kê mọi thành phần + phiên bản (kể cả transitive). Khi có CVE mới, chỉ cần tra SBOM là biết có bị ảnh hưởng không.
- A sai: SBOM chỉ là danh sách, không tự sửa gì. Việc nâng cấp do dev làm.
- B sai: SBOM không liên quan đến mã hóa hay che giấu mã nguồn.
- C sai: SBOM bổ sung cho quét dependency, không thay thế. Vẫn cần công cụ đối chiếu SBOM với cơ sở dữ liệu lỗ hổng, và cả hai vẫn không thấy gói độc hại chưa có advisory.

### Q06: Đáp án **A** (A01: IDOR)
- **A đúng**: đổi ID trên URL là đọc được dữ liệu của người khác → server không kiểm tra quyền sở hữu đối tượng (IDOR, CWE-639). Tương tự *View Basket* ở LAB01 và US-010 của todo-app.
- B sai: không có dữ liệu nào bị diễn giải thành lệnh. `1042` là một ID hợp lệ.
- C sai: A đã **đăng nhập đúng**. Xác thực (bạn là ai) hoạt động bình thường, cái hỏng là **phân quyền** (bạn được làm gì).
- D sai: không liên quan đến mã hóa. Kể cả dùng HTTPS thì lỗi vẫn còn.

### Q07: Đáp án **C** (A05: XSS)
- **C đúng**: dữ liệu người dùng (tham số `q`) được chèn vào trang dưới dạng HTML và chạy được script, tức Cross-Site Scripting (DOM XSS, CWE-79). Theo OWASP 2025, XSS thuộc **A05 Injection**. Đây là challenge *DOM XSS* của LAB02.
- A sai: thiếu CSP là lớp phòng thủ bổ sung (A02), nhưng nguyên nhân gốc là không encode output.
- B sai: không phải lỗi thiết kế nghiệp vụ. Thiết kế "hiển thị lại từ khóa tìm kiếm" vẫn đúng, chỉ là hiện thực không encode.
- D sai: không có ngoại lệ/lỗi nào. Trang chạy "thành công" theo cách nguy hiểm.

### Q08: Đáp án **B** (A02)
- **B đúng**: thư mục `.git` và thư mục sao lưu nằm trong web root, có bật directory listing. Đây là lỗi **cấu hình/triển khai** (A02:2025, OWASP nêu ví dụ *"Directory listing is not disabled on the server"*). Tương tự *Confidential Document* ở LAB03. Lưu ý: A01 là hạng mục **liên quan** (OWASP 2025 map CWE-548/538/219 vào A01 và A01 cũng khuyến nghị tắt directory listing); khóa chọn A02 theo quy tắc "thứ cần sửa là cấu hình/đóng gói". Vì vậy A01 không được dùng làm phương án nhiễu trong câu này.
- A sai: không có thư viện/thành phần bên thứ ba nào lỗi thời hay độc hại. Lộ `.git` có thể dẫn tới tấn công tiếp, nhưng nguyên nhân gốc vẫn là cấu hình.
- C sai: A07 nói về xác thực (đăng nhập, mật khẩu, phiên). Tình huống không có bước đăng nhập, mật khẩu hay phiên nào bị lỗi; QA mở URL và server phục vụ file mà không hề hỏi danh tính. Cái cần sửa là cấu hình/đóng gói, không phải cơ chế xác thực.
- D sai: không nói gì về log/cảnh báo.

### Q09: Đáp án **D** (A06)
- **D đúng**: spec thiếu quy tắc nghiệp vụ (giới hạn số lần dùng, xử lý đồng thời) và code làm đúng theo spec. Đúng định nghĩa *"thiết kế không an toàn không thể sửa bằng hiện thực hoàn hảo"*: lỗ hổng logic nghiệp vụ, race condition. QA phát hiện được bằng STRIDE/abuse case ngay từ khi đọc AC (L05).
- A sai: không có dữ liệu nào bị diễn giải thành lệnh.
- B sai: không có ngoại lệ hay tình huống lỗi nào bị xử lý sai. Hệ thống hoạt động "bình thường" theo spec.
- C sai: A08 nói về việc tin vào code/dữ liệu mà không kiểm tra toàn vẹn (bản cập nhật, deserialization, mass assignment). Ở đây không có dữ liệu nào bị sửa trên đường truyền.

### Q10: Đáp án **A** (A09)
- **A đúng**: có log mà **không có cảnh báo** cho một sự kiện rõ ràng là tấn công (CWE-778), đồng thời **ghi dữ liệu nhạy cảm vào log** (CWE-532). Cả hai đều nằm trong A09:2025, hạng mục được đổi tên thành "Alerting" để nhấn mạnh việc cảnh báo.
- B sai: mật khẩu xuất hiện trong log là lỗi ghi log (CWE-532), không phải lỗi thuật toán mã hóa/băm. Mật khẩu trong CSDL có thể vẫn được băm đúng.
- C sai: câu dẫn nói rõ rate limit hoạt động đúng AC (429 + khóa tạm từ lần thứ 51, không lần thử nào đăng nhập được), nên cơ chế xác thực không hỏng. Nếu không có giới hạn này thì "thiếu giới hạn đăng nhập" (A07) sẽ là một phát hiện riêng, ghi bug riêng. Ở đây cái hỏng là không ai được cảnh báo về đợt tấn công và log chứa mật khẩu.
- D sai: có thể lập luận "cấu hình log sai", nhưng OWASP có hạng mục riêng, cụ thể hơn cho log/cảnh báo (A09). Chọn hạng mục cụ thể nhất.

### Q11: Đáp án **B**
- **B đúng**: sửa đúng chỗ sinh ra vấn đề. Lỗi được xử lý tập trung, người dùng chỉ thấy thông điệp chung + `requestId`, dev vẫn có đủ chi tiết trong log. Middleware `errorhandler` chỉ dùng ở development. Đây là fix cho A02 (hạng mục chính: middleware dành cho dev bật ở bản chạy thật, OWASP A02:2025 Scenario #3) và phần A10 (CWE-209) đi kèm (L05 mục 3.2, LAB03).
- A sai: stack trace vẫn nằm trong HTML response, chỉ bị ẩn khi hiển thị. Xem nguồn trang hoặc dùng `curl` là thấy. Đây là vá triệu chứng.
- C sai: trả 200 cho lỗi làm hỏng ngữ nghĩa HTTP và làm client/monitoring hiểu sai. Thông tin vẫn lộ.
- D sai: WAF là lớp bổ sung, dễ chặn nhầm nội dung hợp lệ và dễ bị vượt qua. Ứng dụng vẫn sinh ra stack trace.

### Q12: Đáp án **C**
- **C đúng**: có đủ ba thành phần của một regression test security (L06 mục 3.2): (1) lặp lại đúng hướng tấn công (token A, ID của B) và kiểm tra không lộ dữ liệu; (2) dữ liệu của B không bị ảnh hưởng; (3) chức năng hợp lệ vẫn chạy. Nhờ (3), một "fix" kiểu chặn mọi request cũng bị phát hiện.
- A sai: chỉ test luồng thuận qua UI. Lỗi IDOR nằm ở API khi đổi ID, và UI không bao giờ tự gửi ID của B.
- B sai: kiểm tra **xác thực** (không token → 401), không kiểm tra **phân quyền** (có token A nhưng truy cập tài nguyên của B). Bản lỗi ban đầu cũng pass bước này.
- D sai: code review không thay thế được việc chạy test. Bug bảo mật cần bằng chứng fix có hiệu lực trước khi chuyển Verified.

### Q13: Đáp án **D** (ranh giới ủy quyền)
- **D đúng**: hệ thống của đối tác là bên thứ ba, không có `scope.md`, không có ủy quyền bằng văn bản. Mọi phép thử, dù "nhẹ", đều là truy cập trái phép. Cách đúng là báo chủ văn phòng để liên hệ chủ hệ thống qua kênh chính thức (`/.well-known/security.txt` theo RFC 9116, hoặc bộ phận bảo mật của đối tác).
- A sai: "chỉ thử một lần" vẫn là tấn công không được phép. Ý định tốt không thay đổi được tính pháp lý.
- B sai: giờ thấp điểm không liên quan đến ủy quyền.
- C sai: thử trên Juice Shop thì được, nhưng việc đó không cho phép bước tiếp theo là thử trên trang đối tác.

### Q14: Đáp án **B** (ranh giới ủy quyền)
- **B đúng**: scope ghi **chính xác** `https://staging.shop.local`. `api.shop.local` là host khác, không có trong danh sách, nên không được thử dù cùng "hệ thống shop" (L06 mục 2.5, điểm 3). Đây là câu hỏi ủy quyền nên phân loại **Chặn: Có**, và không được tự đoán.
- A sai: "cùng hệ thống" không phải căn cứ. Scope liệt kê từng host/URL. `api.shop.local` có thể là production hoặc thuộc bên khác.
- C sai: điều kiện đầu tiên là mục tiêu phải **nằm trong scope**. Việc phương thức có đọc hay ghi chỉ xét sau khi điều kiện này đã thỏa.
- D sai: `qa-pentest` cũng chỉ làm việc trong `scope.md` (CLAUDE.md quy tắc 6). Không vai trò nào được miễn.

### Q15: Đáp án **C**
- **C đúng**: đây là phân luồng đúng theo L06 mục 2.4 và 3.3. Bạn được phép test chức năng, nhưng không được chuyển sang khai thác khi chưa có scope security. Bug vẫn phải ghi ngay kèm bằng chứng, hạng mục nghi ngờ, mức độ đề xuất, rồi chuyển `qa-security`. Dev vẫn sửa được câu truy vấn mà không cần chờ.
- A sai: "thử thêm payload để chắc chắn" là chuyển từ test chức năng sang tấn công. Khi chưa có `scope.md` thì việc này vượt ranh giới. Xác nhận là việc của `qa-security` khi có ủy quyền.
- B sai: dấu hiệu SQL injection là rủi ro nghiêm trọng. Bỏ qua vì "không phải phần việc của mình" là sai trách nhiệm QA.
- D sai: chi tiết lỗ hổng chưa sửa không được chia sẻ ở kênh công khai/chung (L06 mục 2.1).

---

## Gợi ý học lại theo câu sai
| Câu sai | Ôn lại |
|---|---|
| Q01 | L01 (bảng đối chiếu 2025 ↔ 2021) |
| Q02, Q06 | L02 + LAB01 |
| Q03, Q07 | L03 + LAB02 |
| Q04, Q05, Q08 | L04 + LAB03 (Phần A, D3–D5) |
| Q09, Q10, Q11 | L05 + LAB03 (Phần B) |
| Q12, Q15 | L06 mục 2.4, 3.2–3.3 + LAB04 |
| Q13, Q14 | L01 (đạo đức & ranh giới ủy quyền) + L06 mục 2.4–2.5 + `office/templates/security-scope.md` |

# SEC-101: OWASP Top 10 nhập môn

| Trường | Giá trị |
|---|---|
| Trạng thái | Published |
| Lĩnh vực | Security |
| Trình độ | Cơ bản (101) |
| Đối tượng | Chủ văn phòng (làm QA, cần hiểu security để phối hợp với `qa-security`/`qa-pentest`); `qa-manual-tester` (mục tiêu ma trận: OWASP Top 10 mức 1); `dev-member` (mục tiêu ma trận: OWASP Top 10 mức 2) |
| Điều kiện tiên quyết | Hiểu cơ bản về web (HTTP request/response, cookie/session, URL tham số, form); dùng được DevTools của trình duyệt; chạy được lệnh `docker` cơ bản. Không cần kiến thức security trước. |
| Thời lượng ước tính | ~8 giờ: 6 bài × 45 phút (270) + LAB01 45–60 + LAB02 45–60 + LAB03 50 + LAB04 45 (185–215) + quiz 20 = **475–505 phút (~7 giờ 55 – 8 giờ 25)**; thêm 15 phút nếu làm phần tùy chọn LAB03 |
| SME review | `qa-security` |

## Phiên bản OWASP Top 10 sử dụng
- Khóa học dùng **OWASP Top 10:2025** — bản mới nhất mà phòng Đào tạo biết (công bố cuối 2025, thay cho bản 2021). Lý do: người học sẽ phối hợp với `qa-security`/`qa-pentest` trên dự án hiện tại, nên dùng cùng bộ phân loại mới nhất; bản 2025 bổ sung hai hạng mục rất gần với công việc QA (chuỗi cung ứng phần mềm, xử lý tình huống bất thường/lỗi).
- Vì nhiều tài liệu, công cụ và báo cáo cũ vẫn dùng bản 2021, bài L01 có **bảng đối chiếu 2025 ↔ 2021**.
- Danh sách dùng trong khóa:

| Mã 2025 | Hạng mục | Tương ứng 2021 |
|---|---|---|
| A01:2025 | Broken Access Control (gộp cả SSRF) | A01:2021 + A10:2021 SSRF |
| A02:2025 | Security Misconfiguration | A05:2021 |
| A03:2025 | Software Supply Chain Failures | Mở rộng từ A06:2021 Vulnerable and Outdated Components |
| A04:2025 | Cryptographic Failures | A02:2021 |
| A05:2025 | Injection (gồm XSS) | A03:2021 |
| A06:2025 | Insecure Design | A04:2021 |
| A07:2025 | Authentication Failures | A07:2021 Identification and Authentication Failures |
| A08:2025 | Software or Data Integrity Failures | A08:2021 |
| A09:2025 | Security Logging and Alerting Failures | A09:2021 Security Logging and Monitoring Failures |
| A10:2025 | Mishandling of Exceptional Conditions | Mới (một phần từ "poor error handling" trước đây) |

> Đã xác nhận (Q-01 đóng 2026-12-05): `qa-security` đã đối chiếu với https://owasp.org/Top10/2025/; tên và thứ tự A01–A10 ở trên khớp bản chính thức. Chủ văn phòng đã duyệt đề cương dùng bản 2025.

## Mục tiêu học tập (Learning Objectives)
- **LO-1**: Sau khóa học, người học có thể **giải thích** từng hạng mục trong OWASP Top 10:2025 bằng lời của mình — nêu nguyên nhân gốc và một ví dụ cụ thể cho mỗi hạng mục — đạt ≥ 70% câu quiz thuộc LO-1.
- **LO-2**: Sau khóa học, người học có thể **nhận biết** dấu hiệu rủi ro bảo mật trong một tình huống cho trước (user story, AC, màn hình, request/response) và **phân loại** đúng hạng mục OWASP tương ứng — đúng ≥ 4/5 tình huống trong quiz.
- **LO-3**: Sau khóa học, người học có thể **áp dụng** các kỹ thuật kiểm thử cơ bản (sửa ID/tham số, thử payload injection đơn giản, quan sát thông báo lỗi và tài nguyên lộ ra) để tái hiện **ít nhất 5 challenge 1–2 sao** trên OWASP Juice Shop chạy local, có ghi lại bước tái hiện.
- **LO-4**: Sau khóa học, người học có thể **phân tích** nguyên nhân gốc của một lỗ hổng đã tái hiện và **đề xuất** ít nhất một biện pháp phòng ngừa phía dev (ví dụ parameterized query, kiểm tra quyền phía server, tắt stack trace) và một test case kiểm tra lại.
- **LO-5**: Sau khóa học, người học có thể **viết** một báo cáo bug bảo mật theo `office/templates/bug-report.md` (bước tái hiện, tác động, mức độ, hạng mục OWASP) và **xác định** khi nào phải chuyển cho `qa-security`/`qa-pentest`, tuân thủ ranh giới ủy quyền (chỉ test hệ thống trong `scope.md`).

## Nội dung
| Bài | Tiêu đề | Hạng mục OWASP | LO | Lab |
|---|---|---|---|---|
| L01 | Tổng quan: OWASP là gì, Top 10:2025, đối chiếu 2021, tư duy kẻ tấn công vs tư duy tester, đạo đức & ranh giới ủy quyền | Toàn bộ | LO-1, LO-5 | LAB01 (phần dựng môi trường) |
| L02 | Kiểm soát truy cập & xác thực: IDOR, leo thang quyền, đường dẫn admin ẩn, SSRF ở mức khái niệm; mật khẩu yếu, brute force, quản lý session | A01, A07 | LO-1, LO-2, LO-3, LO-4 | LAB01 |
| L03 | Injection: SQL injection, XSS (reflected/DOM/stored), nguyên tắc "không tin dữ liệu đầu vào", parameterized query, output encoding | A05 | LO-1, LO-2, LO-3, LO-4 | LAB02 |
| L04 | Cấu hình, mật mã & chuỗi cung ứng: cấu hình mặc định, file/thư mục lộ, mã hóa & băm mật khẩu sai cách, thư viện lỗi thời, SBOM, tính toàn vẹn của gói/bản cập nhật | A02, A03, A04, A08 | LO-1, LO-2, LO-3, LO-4 | LAB03 |
| L05 | Thiết kế, logging & xử lý ngoại lệ: threat modeling ở mức nhập môn (STRIDE rút gọn), lỗ hổng logic nghiệp vụ, log/cảnh báo, stack trace & fail-open | A06, A09, A10 | LO-1, LO-2, LO-3, LO-4 | LAB03 |
| L06 | Phối hợp trong văn phòng: viết bug bảo mật, phân loại mức độ, viết test case security từ AC, khi nào chuyển `qa-security`/`qa-pentest`, đọc `scope.md` | Toàn bộ | LO-2, LO-4, LO-5 | LAB04 |

## Lab (tất cả trên OWASP Juice Shop chạy localhost)
| Lab | Tiêu đề | Challenge Juice Shop gợi ý (1–2 sao) | LO |
|---|---|---|---|
| LAB01 | Dựng Juice Shop local + Access Control | Score Board (tìm trang ẩn); Admin Section; View Basket (xem giỏ hàng người khác — IDOR) | LO-3, LO-4 |
| LAB02 | Injection | Login Admin (SQLi ở form đăng nhập); DOM XSS; (tùy chọn) Bonus Payload | LO-3, LO-4 |
| LAB03 | Misconfig, dữ liệu lộ & xử lý lỗi (~50 phút) | Confidential Document (thư mục `/ftp` lộ); Error Handling (gây lỗi để lộ stack trace); Phần C2 bắt buộc: kiểm tra toàn vẹn bằng SRI (A08, chạy cục bộ, không cần Juice Shop); (tùy chọn, +15 phút) Exposed Metrics, Privacy Policy | LO-3, LO-4, LO-1 (A08, Phần C2) |
| LAB04 | Từ phát hiện đến báo cáo | Chọn 1 lỗ hổng đã tái hiện ở LAB01–03: viết bug report theo template, phân loại OWASP + mức độ, đề xuất fix cho dev, viết 1 test case kiểm tra lại (regression) | LO-4, LO-5 |

Ghi chú: tên challenge có thể thay đổi theo phiên bản Juice Shop; `training-instructor` chốt danh sách theo phiên bản image dùng thực tế. Không yêu cầu dùng Burp/ZAP — DevTools trình duyệt là đủ cho khóa 101 (Burp/ZAP để dành cho SEC-201).

## Môi trường thực hành
- Docker Desktop (hoặc tương đương) trên máy người học.
- OWASP Juice Shop, image chính thức `bkimminich/juice-shop` (ghim phiên bản cụ thể khi soạn lab), chạy chỉ lắng nghe trên loopback:
  `docker run --rm -p 127.0.0.1:3000:3000 bkimminich/juice-shop`
  → truy cập `http://localhost:3000`. Không publish cổng ra `0.0.0.0`, không triển khai lên máy chủ dùng chung/Internet.
- Trình duyệt có DevTools (Chrome/Firefox).
- ⚠️ **Ranh giới bắt buộc**: mọi lab chỉ thực hành trên **Juice Shop chạy tại localhost của chính người học**. Không thử bất kỳ kỹ thuật nào trong khóa lên website thật, hệ thống của công ty/khách hàng, hay dự án trong `projects/` — kể cả "chỉ để thử". Muốn test hệ thống thật phải có scope ủy quyền bằng văn bản trong `projects/<tên>/04-qa/security/scope.md` và do `qa-security`/`qa-pentest` thực hiện hoặc giám sát. Juice Shop cố ý có lỗ hổng: tắt container sau khi học (`--rm` tự xóa).

## Đánh giá
- Quiz: 15 câu (trắc nghiệm + tình huống), 20 phút. Phân bổ: LO-1 × 5 câu (Q01–Q05), LO-2 × 5 câu tình huống phân loại (Q06–Q10), LO-4 × 2 câu (Q11–Q12), LO-5 × 3 câu (Q13–Q15, trong đó Q13 và Q14 về ranh giới ủy quyền).
- **Đạt quiz** (khớp dòng "Đạt" trong `quiz.md` và `quiz-answers.md`): ≥ 70% (≥ 11/15 câu đúng) **và** đúng ≥ 4/5 câu tình huống LO-2 (Q06–Q10). Lý do: LO-2 đặt chuẩn "đúng ≥ 4/5 tình huống", nên đủ tổng điểm mà chưa đạt LO-2 thì chưa đạt quiz.
- **Đạt từng LO qua quiz** (dùng khi ghi nhận LO và cập nhật ma trận, chi tiết trong `quiz-answers.md`): LO-1 ≥ 4/5; LO-2 ≥ 4/5; LO-4 đúng 2/2 (đúng 1/2 thì xét thêm LAB04 R7/R8); LO-5 ≥ 2/3 **và** bắt buộc đúng Q13, Q14.
- Lab: bắt buộc LAB01, LAB02, LAB03 (tổng cộng ≥ 5 challenge giải được, có ghi bước tái hiện; LAB03 gồm cả Phần C2 về A08) và LAB04 (bug report đạt rubric: tổng ≥ 13/18, các tiêu chí ✔ đều ≥ 1, không vi phạm ranh giới).
- **Tiêu chí đạt khóa**: đạt quiz **và** đúng cả Q13, Q14 (ranh giới ủy quyền) **và** hoàn thành 4 lab bắt buộc **và** LAB04 đạt rubric. Sai Q13 hoặc Q14 → chưa đạt khóa dù tổng điểm đủ; giảng viên trao đổi lại với người học rồi cho làm lại quiz. Vi phạm ranh giới trong bất kỳ lab nào → không đạt khóa.
- Đạt khóa → cập nhật ma trận năng lực: OWASP Top 10 mức 1 (qa-manual-tester, chủ văn phòng); dev-member cần thêm áp dụng được fix trong code dự án (do `dev-lead` xác nhận) để ghi mức 2.

## Truy vết LO → đánh giá
| LO | Kiểm tra bởi |
|---|---|
| LO-1 | Quiz Q01–Q05 (5 câu); LAB03 Phần C2 (A08, SRI) |
| LO-2 | Quiz Q06–Q10 (5 câu tình huống) |
| LO-3 | LAB01, LAB02, LAB03 (cộng dồn ≥ 5 challenge 1–2★) |
| LO-4 | LAB01 Nhiệm vụ 5, LAB02 Nhiệm vụ 5, LAB03 Phần E, LAB04 (R7, R8); Quiz Q11–Q12 |
| LO-5 | LAB04 (R1–R6, R9); Quiz Q13–Q15 |

Đã đối chiếu file thật (2026-12-05): mỗi LO-1..LO-5 có ít nhất một lab hoặc câu quiz kiểm tra.

## Lưu ý trước buổi học đầu tiên
- Các bước thao tác trên Juice Shop **chưa được chạy thử thật**: máy soạn bài và máy SME không có Docker. Nội dung đã được SME đối chiếu với mã nguồn Juice Shop v20.5.0 và các demo cục bộ đã chạy khớp, nhưng hành vi thực tế của container chưa được xác minh.
- Trước buổi học đầu tiên, giảng viên (hoặc người có Docker) chạy toàn bộ danh sách ở `review.md` **mục 4 "Cần chạy xác minh khi có Docker"** trên `bkimminich/juice-shop:v20.5.0` tại `127.0.0.1:3000`, ghi kết quả vào Lịch sử của `review.md`. Nếu có bước không khớp, báo `training-manager` để sửa bài/lab trước khi dạy.
- Liên quan Q-03 (máy người học có Docker hay không): vẫn đang chạy với giả định.

## Giả định (chờ xác nhận)
- Q-01: đã đóng 2026-12-05 (dùng OWASP Top 10:2025 kèm đối chiếu 2021).
- Q-02: trình độ hiện tại của chủ văn phòng về OWASP Top 10 là mức 0–1.
- Q-03: máy người học chạy được Docker.

## Lịch sử
| Ngày | Người | Thay đổi |
|---|---|---|
| 2026-12-05 | training-manager | Tạo đề cương bản Draft, chờ chủ văn phòng duyệt LO/bài/lab và `qa-security` review |
| 2026-12-05 | chủ văn phòng | Duyệt đề cương → `Approved`, giao training-instructor soạn nội dung |
| 2026-12-05 | training-manager | Sau SME review `qa-security` (vòng 2: Approved): xử lý R-08 (thống nhất tiêu chí đạt quiz/khóa với `quiz.md`, `quiz-answers.md`), R-17 (thêm LAB03 Phần C2 vào truy vết LO-1, LAB03 ~50 phút, tính lại tổng thời lượng 475–505 phút); đóng Q-01; thêm "Lưu ý trước buổi học đầu tiên". Trạng thái → `Published` |

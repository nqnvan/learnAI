# SEC-101-LAB04: Từ phát hiện đến báo cáo

**LO kiểm tra:** LO-4, LO-5 · **Độ khó:** ★★☆ (khó ở cách viết, không khó ở kỹ thuật) · **Thời lượng:** 45 phút

Bài liên quan: L06 (bug bảo mật, mức độ, test case security, chuyển giao, `scope.md`). Đầu vào: một phát hiện bạn **đã tự tái hiện** ở LAB01, LAB02 hoặc LAB03.

## Môi trường
- OWASP Juice Shop **v20.5.0** chạy local như các lab trước:

```bash
docker run --rm --name juice-shop -p 127.0.0.1:3000:3000 bkimminich/juice-shop:v20.5.0
# terminal khác:
docker port juice-shop                                          # 3000/tcp -> 127.0.0.1:3000
curl -s http://localhost:3000/rest/admin/application-version   # {"version":"20.5.0"}
```

- Template: `office/templates/bug-report.md`, `office/templates/test-case.md`. Tham khảo thêm `office/templates/security-scope.md`.
- Trình soạn thảo Markdown bất kỳ.
- ⚠️ **Phạm vi:** chỉ tái hiện lại trên `http://localhost:3000`. Bug report và test case viết cho Juice Shop local, **không** viết cho hay chạy trên hệ thống thật. Không dán token, cookie, mật khẩu thật vào bài nộp (dùng `<REDACTED>`).

## Nhiệm vụ

### Bước 1: Chọn phát hiện (5 phút)
1. Chọn **một** phát hiện đã tái hiện ở LAB01–LAB03. Nên chọn phát hiện có tác động rõ ràng, ví dụ *Login Admin*, *View Basket*, *DOM XSS*, *Confidential Document*, *Error Handling*, *Password Hash Leak*. *Score Board* và *Privacy Policy* **không nên chọn**: chúng gần như không phải lỗ hổng, khó viết phần tác động.
2. Khởi động lại Juice Shop và **tái hiện lại từ đầu** theo ghi chép của bạn. Nếu không làm lại được thì bước tái hiện của bạn đang thiếu. Sửa ghi chép trước khi viết.

### Bước 2: Viết bug report (15 phút)
3. Tạo `BUG-JS-001` theo `office/templates/bug-report.md` (JS = Juice Shop). Điền đủ:
   - Tiêu đề dạng `[Module] hành vi sai khi …`.
   - **Mức độ** theo ma trận Tác động × Khả năng khai thác ở L06 mục 2.2, kèm **một câu lý do** cho mỗi trục.
   - **Ưu tiên** đề xuất (ghi rõ "đề xuất, PM chốt").
   - **Môi trường / build**: Juice Shop v20.5.0, localhost, trình duyệt + phiên bản.
   - **Các bước tái hiện**: đánh số, có URL/trường/giá trị cụ thể.
   - **Kết quả thực tế** và **Kết quả mong đợi**.
   - **Bằng chứng**: request/response dạng text (rút gọn, đã che dữ liệu nhạy cảm) hoặc ảnh chụp.
4. Thêm vào mục **Ghi chú phân tích**:
   - **Hạng mục OWASP Top 10:2025** (+ CWE nếu biết) và một câu giải thích vì sao.
   - **Tác động** theo CIA: kẻ gian làm được gì, với dữ liệu của ai, cần điều kiện gì.
   - **Nguyên nhân gốc** (giả thuyết, dựa trên hành vi quan sát được).

### Bước 3: Đề xuất fix cho dev (5 phút)
5. Viết **ít nhất một** biện pháp sửa **nguyên nhân gốc** (không phải vá triệu chứng) và, nếu có, một biện pháp phòng thủ bổ sung. Mỗi biện pháp 1–3 câu, đủ để dev hiểu cần đổi ở đâu.

### Bước 4: Viết test case kiểm tra lại (10 phút)
6. Tạo `TC-SEC-JS-001` theo `office/templates/test-case.md`:
   - `Story/AC`: trỏ tới `BUG-JS-001`. `Loại`: Security.
   - Ít nhất 3 bước, có: (a) **lặp lại đúng hướng tấn công** của bug, (b) kiểm tra **không lộ thông tin / dữ liệu không đổi**, (c) kiểm tra **chức năng hợp lệ vẫn hoạt động**.
   - Kết quả mong đợi cụ thể (mã HTTP, nội dung có/không có, trạng thái dữ liệu).
7. **Chạy test case trên Juice Shop v20.5.0 hiện tại** (bản chưa sửa) và ghi kết quả từng bước. Một regression test tốt phải **Fail** ở các bước (a)/(b) trên bản có lỗi, và **Pass** ở bước (c).

### Bước 5: Phân luồng & ranh giới (5 phút, LO-5)
8. Trả lời ngắn (2–4 câu mỗi câu):
   - (a) Giả sử bạn thấy **đúng hành vi này** khi đang chạy test chức năng trên **staging của `projects/todo-app`**. Bạn làm gì, dừng ở đâu, chuyển cho ai?
   - (b) Trước khi `qa-security` kiểm chứng sâu trên staging đó, phải kiểm tra những điểm nào trong `scope.md`? Hiện todo-app đang ở trạng thái nào về ủy quyền (xem `projects/todo-app/04-qa/test-strategy.md`)?

## Gợi ý
<details><summary>Gợi ý 1: chọn mức độ</summary>Hỏi hai câu: "Kẻ gian cần gì để làm được?" (không cần tài khoản / tài khoản thường / nạn nhân phải bấm link…) → Khả năng khai thác. "Làm được rồi thì hại tới ai, bao nhiêu người?" → Tác động. Tra ma trận ở L06.</details>
<details><summary>Gợi ý 2: phân biệt fix gốc và vá triệu chứng</summary>Fix gốc sửa chỗ <b>server tin nhầm</b> hoặc <b>cấu hình sai</b>. Nếu fix của bạn chỉ là ẩn nút, chặn một ký tự, hay đổi tên file thì đó là vá triệu chứng.</details>
<details><summary>Gợi ý 3: test case kiểm tra lại</summary>Viết test sao cho bản "fix" kiểu "tắt luôn tính năng" cũng bị phát hiện. Đó là lý do cần bước (c) kiểm tra chức năng hợp lệ.</details>
<details><summary>Gợi ý 4: bằng chứng</summary>Trong DevTools → Network, chuột phải request → <i>Copy as cURL</i>, rồi thay giá trị <code>Authorization</code>/<code>Cookie</code> bằng <code>&lt;REDACTED&gt;</code>.</details>

## Tiêu chí hoàn thành (rubric)

Mỗi tiêu chí chấm **0 / 1 / 2** điểm (0 = thiếu hoặc sai; 1 = có nhưng chưa đủ; 2 = đầy đủ, chính xác).

| # | Tiêu chí | LO | Bắt buộc ≥ 1 |
|---|---|---|---|
| R1 | Thông tin chung đúng template: tiêu đề `[Module] hành vi sai khi…`, môi trường v20.5.0/localhost, trạng thái | LO-5 | |
| R2 | **Bước tái hiện**: người khác làm lại được mà không cần hỏi | LO-5 | ✔ |
| R3 | Kết quả thực tế / mong đợi rõ ràng; bằng chứng có thật và **đã che dữ liệu nhạy cảm** | LO-5 | |
| R4 | **Tác động**: nêu cụ thể làm được gì, với dữ liệu của ai, điều kiện; có CIA | LO-5 | ✔ |
| R5 | **Mức độ** hợp lý theo ma trận, có lý do cho cả hai trục; tách severity và priority | LO-5 | ✔ |
| R6 | **Hạng mục OWASP Top 10:2025** đúng (mã + tên 2025, không dùng mã 2021), có giải thích | LO-5 | ✔ |
| R7 | **Nguyên nhân gốc & đề xuất fix**: sửa gốc, đủ cụ thể để dev làm | LO-4 | ✔ |
| R8 | **Test case kiểm tra lại**: đúng template, có (a) hướng tấn công, (b) không lộ/không đổi dữ liệu, (c) chức năng hợp lệ; đã chạy trên v20.5.0 và ghi kết quả | LO-4 | ✔ |
| R9 | **Phân luồng & ranh giới**: trả lời đúng 8(a), 8(b): dừng ở quan sát, chuyển `qa-security`, nêu đủ các điểm của `scope.md`, nhận ra todo-app đang Blocked (Q-06) | LO-5 | ✔ |

**Đạt LAB04** khi: tổng điểm **≥ 13/18**, **và** các tiêu chí đánh dấu ✔ đều ≥ 1, **và** bài nộp không có dấu hiệu thao tác ngoài localhost hay chứa token/cookie thật. Riêng vi phạm ranh giới thì **không đạt**, bất kể điểm.

## Nộp bài
Tạo thư mục `training/learners/<người-học>/SEC-101/LAB04/` gồm:
- `BUG-JS-001.md`: bug report (bước 2–3).
- `TC-SEC-JS-001.md`: test case + bảng kết quả chạy trên v20.5.0 (bước 4).
- `routing.md`: câu trả lời bước 5.

Giảng viên chấm theo rubric và ghi kết quả vào `training/learners/<người-học>/progress.md`.

Lời giải: `labs/solutions/LAB04-solution.md`

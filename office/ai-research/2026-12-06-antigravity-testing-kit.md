# Đánh giá bộ skill QA: antigravity-testing-kit

- **Ngày**: 2026-12-06
- **Nguồn**: https://github.com/anhtester/antigravity-testing-kit (commit `8e33c0e`, 2026-07-23), giấy phép MIT
- **Người đánh giá**: Điều phối viên (thay ai-researcher)
- **Mã phát hiện**: AIR-001 → AIR-006
- **Kết luận**: **Không cài nguyên bộ. Chọn lọc nội dung đưa vào văn phòng qua `/ai-change`.**

## 1. Bộ kit có gì

| Phần | Số lượng | Nội dung |
|---|---|---|
| `.agent/skills/` | 10 skill | RBT manual testing, QA automation engineer, requirements analyzer, UI debug, smart locator, locator healer, test data generator, flaky test analyzer, framework architect, Jira |
| `.agent/workflows/` | 16 lệnh slash | sinh TC (QUICK / FULL RBT), sinh automation từ TC hoặc luồng UI, API từ Swagger, pairwise đa module, flaky, locator, Jira/Xray |
| `.agent/rules/` | 6 rule | automation chung, ưu tiên locator, Playwright, Selenium, Appium, API |
| `plans/`, `prompt_templates/` | 3 quy trình 6 bước + 11 prompt | bản copy-paste cho người dùng ChatGPT/Claude web |
| `scripts/` | khoảng 3.200 dòng Node.js | Markdown → Excel, Jira/Xray, Google Sheets |
| `practices/` | mẫu | requirement và TC mẫu (CRM, API) |

Tổng cộng khoảng 6.000 dòng skill/workflow/rule, viết bằng tiếng Việt, nội dung nghề QA chắc tay.

## 2. Điểm mạnh

1. **Checklist validation theo 15 loại trường** (text, email, phone, date, number, file upload, password, OTP, date range, rich text, multi-select, slider…). Đây là phần giá trị nhất, cụ thể hơn hẳn mục "phân vùng tương đương, giá trị biên" hiện có trong `qa-test-designer`.
2. **Checklist tình huống nâng cao**: bấm gửi hai lần, hai người cùng sửa một bản ghi, hết phiên giữa chừng, mất mạng khi submit, tiếng Việt có dấu/emoji/RTL, điều hướng bằng bàn phím, bộ mã HTTP cần assert cho API.
3. **Cổng tự kiểm 5 tiêu chí** trước khi nộp TC: ID không trùng, bước khớp 1-1 với kết quả mong đợi, dữ liệu cụ thể, mỗi trường có ít nhất 1 case positive và 2 case negative/boundary, đủ metadata automation.
4. **Metadata automation trên từng TC**: `Automatable` (Yes/No/Partial), `Auto Type` (UI/API/Unit), tag `@Smoke/@Regression/@CriticalPath`. Template hiện tại chỉ có "Ứng viên automation: Có/Không".
5. **Rule automation tốt**: bảng ưu tiên locator theo ngữ nghĩa, cấm sleep cứng, Definition of Done (pass ổn định 2 lần liên tiếp, dữ liệu random nhưng truy vết được, dọn log debug).
6. **Phương pháp phân tích flaky test và sửa locator hỏng**, **pairwise nhiều chiều** bằng `allpairspy`, **sinh API test từ OpenAPI**. Văn phòng hiện chưa có các phần này.
7. Giấy phép MIT: được phép dùng lại và sửa, chỉ cần giữ ghi chú bản quyền.

## 3. Vấn đề và rủi ro

### 3.1. Không chạy được nguyên trạng trên Claude Code
- Viết cho **Antigravity (Gemini)**: thư mục `.agent/`, frontmatter workflow có khóa `skills:`, gọi tool `view_file`, `read_url_content`, artifact `task.md`, chế độ Planning/Fast. Claude Code dùng `.claude/skills/<tên>/SKILL.md` và không hiểu các lệnh này.
- Tên skill có dấu cách và chữ hoa (`RBT Manual Testing`, `QA Automation Engineer`), không hợp lệ cho Claude Code (cần chữ thường, nối bằng gạch ngang). Cách đặt tên cũng không thống nhất (`jira_integration` so với `Locator Healer Agent`).
- `TIPS_QUOTA.md` nói về quota Gemini/Antigravity, không áp dụng được cho văn phòng.

### 3.2. Xung đột với quy trình của văn phòng
| Bộ kit | Văn phòng | Hệ quả |
|---|---|---|
| Một agent làm hết, từ requirement đến TC, script và báo cáo | Tách vai: BA → test-designer → qa-lead → qa-manager → automation | Cài nguyên bộ sẽ đi tắt qua cổng review 2 vòng |
| TC xuất thành **một bảng Markdown lớn** cho mỗi module, ID dạng `CRM_CUST_TC_001` | **Mỗi TC một file** `TC-<MODULE>-XXX.md`, trỏ tới US/AC, có trạng thái review | Phá quy tắc 2 (template) và quy tắc 4 (truy vết) |
| FULL RBT **dừng chờ người dùng** sau mỗi bước, câu hỏi Q1, Q2… nằm trong chat | Câu hỏi ghi vào `open-questions.md`, phân loại chặn/không chặn, cho phép "chạy với giả định" | Ngược quy tắc 1 và quy tắc 10 |
| `requirements_analyzer` tự sinh requirement từ website | Requirement thuộc BA | Chồng vai trò |
| Rule E3: test fail thì **tự sửa code cho đến khi PASS** (tối đa 5 vòng), cấm hỏi người dùng | `qa-automation` phải phân loại thất bại: bug sản phẩm, lỗi test hay flaky | **Rủi ro che giấu bug thật**: AI có thể sửa assertion/locator để test xanh trong khi sản phẩm sai. Đây là điểm nguy hiểm nhất. |
| Checklist trường text có payload XSS/SQLi; workflow tự mở browser khám phá ứng dụng | Quy tắc 6: security chỉ chạy trên hệ thống có `scope.md` ủy quyền | Payload chỉ nên coi là validation đầu vào cơ bản; phải đối chiếu scope trước khi chạy |

### 3.3. Lỗi chất lượng trong chính bộ kit
- `rbt_manual_testing/SKILL.md` **bị hỏng do merge**: dòng "Sinh validation tes6. **Xuất ra bảng Markdown**…" bị cắt giữa chừng, bảng checklist và khối Anti-Patterns bị lặp. Skill quan trọng nhất lại lỗi.
- Đường dẫn tuyệt đối trên máy tác giả: `file:///Users/anhtester/AnhTester/...` (dẫn tới `sheet_writer.js`).
- `scripts/integrations/jira/package.json`: các script npm gọi `node jira/jira_fetcher.js` trong khi `package.json` đã nằm sẵn trong thư mục `jira/`, nên `npm run fetch` sẽ không tìm thấy file.
- `xlsx@^0.18.5` (dùng trong convert_excel và google_sheet): bản cuối trên npm, có lỗ hổng đã công bố (prototype pollution, ReDoS) và không còn được vá trên npm.
- Google Sheets xin quyền `spreadsheets` (đọc/ghi mọi sheet) cùng `drive.readonly`, rộng hơn mức cần.
- Cùng một prompt nằm ở 3 nơi (`prompt_templates/`, `prompt_workflow_template/`, `plans/*/prompt.txt`), khó giữ đồng bộ.
- Đã đọc lướt các script: không thấy `eval`, `child_process` hay gọi tới host lạ. Chỉ gọi Jira, Xray và Google API như mô tả.

## 4. Đánh giá từng phần

| AIR | Phần | Mức phù hợp | Vòng radar | Đề xuất |
|---|---|---|---|---|
| AIR-001 | Checklist validation 15 loại trường + tình huống nâng cao | Cao | **Áp dụng** | Thành tài liệu tham chiếu QA; `qa-test-designer` bắt buộc dùng, `qa-lead` soát theo |
| AIR-002 | Cổng tự kiểm 5 tiêu chí + metadata automation (Automatable / Auto Type / Tags / Risk Level) | Cao | **Áp dụng** | Bổ sung vào `test-case.md` và `tc-review.md` (giữ định dạng TC hiện tại) |
| AIR-003 | Rule automation: ưu tiên locator, smart wait, DoD pass 2 lần, quy trình flaky, sửa locator | Cao | **Áp dụng** (có sửa) | Bổ sung cho `qa-automation`. **Sửa rule tự sửa test**: tối đa 3 vòng, phải phân loại lỗi trước; cấm sửa assertion/kết quả mong đợi để test xanh |
| AIR-004 | Pairwise đa module (`allpairspy`), API test từ OpenAPI | Trung bình | **Thử nghiệm** | Thử trên một dự án thật rồi mới chuẩn hóa |
| AIR-005 | Quy trình FULL RBT 6 bước, prompt `plans/` | Trung bình | **Theo dõi** | Văn phòng đã có tương đương (strategy theo rủi ro, open-questions, ma trận truy vết). Có thể làm **tư liệu cho phòng Đào tạo** (`/train` khóa RBT) |
| AIR-006 | Jira/Xray, Google Sheets, Markdown → Excel, `TIPS_QUOTA`, Selenium/Appium rules | Thấp | **Bỏ qua** (lúc này) | Văn phòng lưu bằng file, chưa có Jira. Khi cần xuất Excel thì viết lại converter dùng thư viện còn được vá |

## 5. Đề xuất triển khai

Chạy qua `/ai-change` (quy tắc 9). Mức dự kiến **Vừa**: không thêm phòng ban, không đổi gate, không mở rộng quyền tools.

1. **AIC – Checklist thiết kế test** (AIR-001 + AIR-002): tạo tài liệu tham chiếu checklist validation; cập nhật `qa-test-designer`, `qa-lead`, `office/templates/test-case.md`, `office/templates/tc-review.md`, skill `tc-review`.
2. **AIC – Chuẩn automation** (AIR-003): tạo tài liệu tham chiếu rule automation; cập nhật `qa-automation` và phần thực thi trong `office/workflow.md`.
3. Ghi nguồn MIT (tác giả Anh Tester) ở đầu mỗi tài liệu chuyển thể.
4. Không copy thư mục `.agent/`, `scripts/` hay `TIPS_QUOTA.md` vào văn phòng.

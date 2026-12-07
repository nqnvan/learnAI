# Quy trình làm việc của văn phòng

## 1. Luồng tổng thể

```mermaid
flowchart LR
  Owner([Chủ văn phòng]) --> PM
  PM -->|Brief + scope| BA
  BA -->|User stories + AC| DM[Dev Manager]
  BA -->|User stories + AC| QM[QA Manager]
  DM -->|Tech design| DL[Dev Lead]
  DL -->|Tasks| DEV[Dev Members]
  DEV -->|PR| DL
  QM -->|Test strategy| QL[QA Lead]
  QL -->|Test plan + phân công| TD[Test Designer]
  TD -->|Test cases| QL
  QL -->|Review vòng 1| QM
  QM -->|Approve| EX[Manual Tester]
  QM -->|Approve| AU[Automation]
  QL --> PF[Performance]
  QL --> SEC[Security]
  QL --> PT[Pentest]
  EX -->|Bugs| DL
  AU -->|Kết quả CI| QL
  PF & SEC & PT -->|Báo cáo| QM
  QM -->|QA sign-off| PM
  PM -->|Go/No-Go| Owner
  AI[Phòng AI] -.->|Agent, skill, workflow, template| PM & BA & DM & QM
  TM[Training Manager] -->|Đề cương| TI[Training Instructor]
  TI -->|Bài/lab/quiz| SME[SME: Security / Pentest / Automation / Dev…]
  SME -->|Review| TM
  TM -.->|Khóa học| Owner
```

## 2. Các giai đoạn và cổng kiểm soát

| # | Giai đoạn | Chủ trì | Đầu ra | Gate để sang bước sau |
|---|---|---|---|---|
| 1 | Khởi tạo | PM | `00-brief.md`, `plan.md` | Mục tiêu, phạm vi in/out, tiêu chí thành công rõ ràng |
| 2 | Phân tích | BA | `01-requirements/stories/*.md` | Mỗi story có AC dạng Given/When/Then, không còn câu hỏi mở chặn |
| 3 | Thiết kế kỹ thuật | Dev Manager | `02-design/tech-design.md` | Dev Manager duyệt; QA Manager đã đọc phần rủi ro |
| 4 | Chiến lược & kế hoạch test | QA Manager → QA Lead | `04-qa/test-strategy.md`, `test-plan.md` | Xác định loại test cần (functional/auto/perf/sec/pentest) |
| 5 | Viết test case | Test Designer | `04-qa/test-cases/*.md` | 100% AC được phủ |
| 6 | Review test case | QA Lead → QA Manager | `04-qa/reviews/*.md` | Trạng thái `Approved` |
| 6b | Review delta sau tech design | Test Designer → QA Lead | TC cập nhật + `04-qa/reviews/<ngày>-delta.md` | Tech design/OpenAPI đã duyệt; mọi endpoint "(giả định)" đã thay bằng endpoint thật; QA Lead `Approved` phần thay đổi. TC phụ thuộc API **không được thực thi** khi delta chưa xong |
| 7 | Phát triển | Dev Lead → Dev Members | code + unit test | Lead review pass, unit test xanh |
| 8 | Thực thi test | Manual / Automation / Perf / Security / Pentest | `04-qa/execution/`, `bugs/`, báo cáo | Không còn bug Critical/High mở |
| 9 | Release gate | PM (+ QA Manager, Dev Manager) | `05-release/go-no-go.md` | Quyết định Go/No-Go có lý do |

Bước 3 và 4–6 **chạy song song** sau khi bước 2 xong.

**Review delta (6b)**: TC viết trước khi tech design/OpenAPI được duyệt phải ghi endpoint, method, tên trường API kèm "(giả định)". Khi bước 3 đạt gate (hoặc tech design/OpenAPI thay đổi sau đó), `qa-test-designer` cập nhật endpoint/bước trong TC, bỏ nhãn "(giả định)", đưa các TC đổi về `In Review`; `qa-lead` chỉ review phần thay đổi (không cần QA Manager review lại, trừ khi thay đổi làm đổi độ phủ AC hoặc phạm vi). Nếu tech design xong trước khi viết TC thì bỏ qua 6b.

**Thực thi automation (bước 8)**: `qa-automation` làm theo chuẩn `office/references/qa-automation-standards.md`. Mỗi thất bại được **phân loại trước khi sửa** (bug sản phẩm / lỗi test / flaky) kèm bằng chứng. Bug sản phẩm → `04-qa/bugs/BUG-*.md` (template `bug-report.md`, trỏ TC ID), không sửa test; **không sửa assertion/kết quả mong đợi** để test xanh (nguồn là TC `Approved`). Môi trường/dịch vụ phụ thuộc không sẵn sàng → `Blocked`, báo `qa-lead`, không tiêu vòng sửa. Chỉ lỗi test/flaky được tự sửa, tối đa 3 vòng mỗi test; quá 3 vòng → skip/quarantine có lý do và báo `qa-lead`. Kết quả ghi `04-qa/execution/run-<ngày>.md` (PASS/FAIL/SKIP → Pass/Fail/Skipped). Trước khi báo cáo, `qa-automation` chạy `python3 -I tools/qa-guard/qa_guard.py assertions projects/<tên>` phải đạt — đổi assertion chỉ hợp lệ khi có căn cứ theo chuẩn mục 7c; Điều phối viên chạy lại sau bước này — lỗi hoặc cảnh báo cần xác nhận (thay đổi có căn cứ, skip/fixme, can thiệp trang) → `qa-lead` xác nhận trước khi chấp nhận PASS — và chỉ cập nhật ảnh chụp (`--accept`) khi `qa-lead` chấp nhận (`tools/qa-guard/README.md`).

## 2b. Câu hỏi mở và chế độ "chạy với giả định"

Mọi câu hỏi ghi vào `projects/<tên>/open-questions.md` (template `office/templates/open-questions.md`), mỗi câu phân loại **Chặn? Có/Không**.

| Loại | Ví dụ | Agent làm gì |
|---|---|---|
| **Không chặn** | Mức ưu tiên, độ dài trường, ngưỡng hiển thị, định dạng ngày, trình duyệt hỗ trợ | Ghi đề xuất mặc định vào cột "Đề xuất mặc định" (mã `A-xx` nếu có); trong tài liệu ghi mục "Giả định (chờ xác nhận Q-xx)"; **tiếp tục làm**. Tài liệu có thể `Ready`/`Approved`. |
| **Chặn** | Bảo mật/ủy quyền (scope security/pentest), thay đổi phạm vi lớn (thêm/bớt tính năng, tích hợp mới), chính sách xác thực (mật khẩu, phiên, khóa tài khoản), pháp lý/dữ liệu cá nhân | **Không đoán, không áp dụng mặc định.** Tài liệu phụ thuộc giữ `Draft`/`Blocked`; báo chủ văn phòng. Có thể ghi đề xuất để tham khảo. |
| **Trong test case** | Giá trị mong đợi phụ thuộc Q-xx chưa chốt | Ghi "Chờ Q-xx" (kèm đề xuất nếu có); bước đó **không tính pass/fail** — khi thực thi ghi `Blocked (Q-xx)`. |

Khi không chắc một câu hỏi có chặn hay không → coi là **chặn**. Khi câu hỏi được chốt: cập nhật Trạng thái trong `open-questions.md`, tài liệu bị ảnh hưởng cập nhật giả định và ghi "Lịch sử thay đổi"; nếu quyết định khác đề xuất mặc định, các TC liên quan đi qua review delta như bước 6b.

## 3. Cấu trúc thư mục dự án

```
projects/<tên-dự-án>/
├── 00-brief.md
├── plan.md
├── open-questions.md
├── 01-requirements/
│   ├── prd.md
│   └── stories/US-001-*.md
├── 02-design/tech-design.md
├── 03-dev/tasks.md            # và/hoặc code thật trong repo
├── 04-qa/
│   ├── test-strategy.md
│   ├── test-plan.md
│   ├── test-cases/TC-*.md
│   ├── test-data/             # dữ liệu test dùng chung (ký tự đặc biệt ghi {U+XXXX}, payload JSON…)
│   ├── reviews/
│   ├── execution/
│   │   ├── run-<ngày>.md
│   │   └── evidence/<ngày>/   # bằng chứng được giữ cùng run (trace, screenshot, log) — file trích trong run phải tồn tại
│   ├── bugs/BUG-*.md
│   ├── automation/
│   ├── performance/
│   └── security/{scope.md, security-report.md, pentest-report.md}
└── 05-release/go-no-go.md
```

## 3b. Phòng Đào tạo

Luồng xây khóa học (`/train`):

| # | Bước | Chủ trì | Đầu ra | Gate |
|---|---|---|---|---|
| T1 | Đề cương | Training Manager | `syllabus.md` | Có LO đo được, đối tượng, tiên quyết; chủ văn phòng duyệt → `Approved` |
| T2 | Soạn nội dung | Training Instructor | `lessons/`, `labs/`, `quiz.md`, `quiz-answers.md` | Mỗi LO có ít nhất 1 lab/câu quiz; code mẫu đã chạy thử |
| T3 | Review chuyên môn | SME (qa-security, qa-pentest, qa-automation, dev-lead…) | `review.md` | `Approved`; lab an toàn, đúng phạm vi |
| T4 | Phát hành | Training Manager | catalog cập nhật, trang học build lại | Trạng thái `Published`; `node training/site/build.mjs` + xuất bản lại trang |

Nguồn nhu cầu đào tạo: yêu cầu của chủ văn phòng, bug lặp lại, phát hiện `SEC-`/`PT-`, nhận xét review.

```
training/
├── catalog.md
├── skill-matrix.md
├── open-questions.md
├── courses/<COURSE-ID>/
│   ├── syllabus.md
│   ├── lessons/L01-*.md
│   ├── labs/LAB01-*.md
│   ├── labs/solutions/
│   ├── quiz.md
│   ├── quiz-answers.md
│   └── review.md
├── learners/<người-học>/progress.md
└── site/                     # trang học: build.mjs, template.html → index.html
```

## 3c. Tầng 2 — Phòng Nội dung sáng tạo

Tầng 2 là mảng riêng, **không** nối vào luồng PM → BA → Dev → QA của Tầng 1. Chủ văn phòng làm việc trực tiếp với phòng.

```mermaid
flowchart LR
  Owner([Chủ văn phòng]) -->|Chủ đề, mục tiêu| CC[content-creator]
  CC -->|Brief + ý tưởng| CR[content-reviewer]
  CR -->|Top ý tưởng an toàn| Owner
  Owner -->|Chọn ý tưởng| CC
  CC -->|Bài/kịch bản| CR
  CR -->|Approved| VP[ai-video-producer]
  VP -->|Gói prompt| Owner
  Owner -->|Clip/ảnh/giọng AI| VP
  VP -->|Video thành phẩm| CR
  CR -->|Approved| Owner
  Owner -->|Tự đăng| Channel([Kênh: TikTok, YouTube, Facebook…])
```

| # | Bước | Chủ trì | Đầu ra | Gate |
|---|---|---|---|---|
| C1 | Brief | content-creator | `brief.md` | Có mục tiêu, khán giả, kênh, giọng điệu; chủ văn phòng duyệt |
| C2 | Ý tưởng | content-creator | `ideas.md` | ≥ 5 ý tưởng, chấm điểm, top 3; reviewer loại ý tưởng rủi ro |
| C3 | Chọn | Chủ văn phòng | — | Chọn 1 ý tưởng |
| C4 | Viết nội dung | content-creator | `pieces/CNT-*.md` | Có nguồn cho mọi số liệu |
| C5 | Kiểm duyệt nội dung | content-reviewer | `reviews/CR-*.md` | `Approved` (tối đa 2 vòng sửa) |
| C6 | Sản xuất video AI / đầu ra khác | ai-video-producer (+ chủ văn phòng chạy công cụ AI) | `video/VID-*/` | Đủ asset, có nhạc có giấy phép, có nhãn AI |
| C7 | Kiểm duyệt thành phẩm | content-reviewer | `reviews/CR-*.md` | `Approved` → chủ văn phòng đăng |

```
content/
├── catalog.md
└── <chiến-dịch>/
    ├── brief.md
    ├── ideas.md
    ├── open-questions.md
    ├── pieces/CNT-001-*.md
    ├── reviews/CR-001-*.md
    └── video/VID-001-*/
        ├── production.md
        ├── subtitles.srt
        ├── assets/          # clip, ảnh, giọng đọc do chủ văn phòng tạo bằng công cụ AI
        └── output/          # video đã dựng
```

## 3d. Phòng AI

Phòng AI sở hữu **hạ tầng AI của văn phòng** và phục vụ cả Tầng 1 lẫn Tầng 2. **Mọi cập nhật** — agent, skill, workflow, template, prompt, hook, mô hình 3D văn phòng (`office/office-3d.html`), mã trang học (`training/site/`), công cụ nội bộ, tài liệu tham chiếu (`office/references/`), `CLAUDE.md` — đều đi qua phòng AI bằng `/ai-change`, kể cả khi phòng ban khác đề xuất. Sản phẩm nghiệp vụ (`projects/`, nội dung khóa học, `content/`) vẫn do phòng ban tương ứng làm.

```mermaid
flowchart LR
  Owner([Chủ văn phòng]) -->|Yêu cầu cập nhật| AM[ai-manager]
  Depts([Phòng ban khác]) -->|Đề xuất cải tiến| AM
  AR[ai-researcher] -->|Tin AI mới phù hợp| AM
  AM -->|AIC + tiêu chí + phạm vi ảnh hưởng| AD[ai-developer]
  AD -->|Bản đề xuất proposed/| AQ[ai-qa]
  AQ -->|Changes Requested| AD
  AQ -->|Approved| AM
  AM -->|Quyết định triển khai| AD
  AD -->|Áp dụng + đồng bộ file liên quan| Files[(Agent, skill, workflow, 3D, trang học…)]
  AQ -.->|Smoke check| Files
```

| # | Bước | Chủ trì | Đầu ra | Gate |
|---|---|---|---|---|
| A1 | Tiếp nhận | ai-manager | `office/ai-changes/AIC-xxx-*/request.md` | Có tiêu chí chấp nhận, danh sách file ảnh hưởng, mức độ; mức `Lớn` có chủ văn phòng đồng ý |
| A2 | Phát triển | ai-developer | `proposed/`, `dev-notes.md` | Tự kiểm tra xong (cú pháp/build/chạy thử) |
| A3 | Đánh giá/review | ai-qa | `review.md` (+ `office/ai-evals/`) | `Approved` (tối đa 2 vòng sửa) |
| A4 | Triển khai | ai-developer (ai-manager quyết định) | File thật + file liên quan + `office/changelog.md` | `Deployed`; ai-qa smoke check đạt |

Mức độ: **Nhỏ** (câu chữ, một file) / **Vừa** (agent/skill/template mới, đổi hành vi) / **Lớn** (thêm/bỏ phòng ban, đổi gate, mở rộng quyền tools — cần chủ văn phòng xác nhận).

**Nghiên cứu AI** (`/ai-research`): `ai-researcher` cập nhật liên tục thông tin AI mới vào `office/ai-research/`, đánh giá lợi ích/chi phí/rủi ro; phát hiện `Đề xuất áp dụng` được chủ văn phòng chọn sẽ thành AIC.

```
office/
├── ai-changes/AIC-xxx-<slug>/   # request.md, proposed/, dev-notes.md, review.md
├── ai-research/                 # README.md (radar, đề xuất), YYYY-MM-DD-<chủ-đề>.md
├── ai-evals/<agent>/            # rubric, golden set, results (ai-qa)
├── ai-evals/pilots/<pilot>/     # pilot đo lường quy trình trên dự án thật: README, baseline, log, report-<ngày> (ai-qa; dữ liệu dự án chỉ đọc)
└── references/                  # tài liệu tham chiếu dùng chung cho agent (ví dụ qa-test-design-checklist.md, qa-automation-standards.md) + THIRD-PARTY-NOTICES.md (giấy phép nguồn chuyển thể); phòng chuyên môn là SME

tools/                           # công cụ nội bộ do Phòng AI sở hữu (thêm/sửa qua /ai-change)
├── media/                       # môi trường Python (.venv-img, .venv-tts) cho ai-video-producer (Tầng 2)
├── qa-metrics/                  # collect.py (Python 3 thư viện chuẩn, chạy python3 -I) — thu thập chỉ số pilot QA M1–M7, chỉ đọc projects/<tên>/, không đọc .secrets/, không theo symlink
└── qa-guard/                    # qa_guard.py (Python 3 thư viện chuẩn, chạy python3 -I) — kiểm rule QA bằng máy: quét byte, metadata TC, thay đổi assertion so với ảnh chụp; chỉ đọc (trừ assertions --accept ghi 04-qa/automation/.qa-guard/assertions.json), không đọc .secrets/, không theo symlink; legacy/<dự-án>.txt = danh sách TC cũ
```

## 4. Quy ước ID
- User story: `US-001`, AC: `US-001-AC1`
- Task dev: `T-001`
- Test case: `TC-<module>-001` (ví dụ `TC-LOGIN-001`)
- Bug: `BUG-001`
- Kết quả bảo mật: `SEC-001`, pentest: `PT-001`
- Tầng 2: ý tưởng `IDEA-001`, nội dung `CNT-001`, review nội dung `CR-001`, video `VID-001`, cảnh `S01`
- Phòng AI: yêu cầu thay đổi `AIC-001`, phát hiện nghiên cứu `AIR-001`
- Khóa học: `<LĨNH-VỰC>-<101|201|301>` (ví dụ `SEC-101`, `PTEST-201`, `AUTO-101`); bài `SEC-101-L01`, lab `SEC-101-LAB01`, mục tiêu học tập `LO-1`

## 5. Ma trận RACI rút gọn (Tầng 1)

R = thực hiện, A = chịu trách nhiệm cuối, C = tham vấn, I = được thông báo

| Hoạt động | PM | BA | Dev Mgr | Dev Lead | Dev | QA Mgr | QA Lead | QA Member |
|---|---|---|---|---|---|---|---|---|
| Phạm vi & kế hoạch | A/R | C | C | I | I | C | I | I |
| Yêu cầu & AC | A | R | C | C | I | C | C | I |
| Thiết kế kỹ thuật | I | C | A | R | C | C | I | I |
| Code & unit test | I | I | A | C | R | I | I | I |
| Test strategy | I | C | C | I | I | A/R | C | I |
| Viết test case | I | C | I | I | I | A | C | R |
| Review test case | I | C | I | I | I | A | R | I |
| Thực thi test & bug | I | I | I | C | C | A | R | R |
| Go/No-Go | A/R | C | C | I | I | C | I | I |

## 6. Mức độ nghiêm trọng của bug
- **Critical**: mất dữ liệu, sập hệ thống, lỗ hổng bảo mật khai thác được, chặn luồng chính không có đường vòng.
- **High**: chức năng chính sai, có đường vòng nhưng khó.
- **Medium**: chức năng phụ sai hoặc có đường vòng dễ.
- **Low**: lỗi giao diện, chính tả, gợi ý cải thiện.

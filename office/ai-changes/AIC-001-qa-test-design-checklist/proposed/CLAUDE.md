# My AI Office — Sổ tay vận hành

Đây là một "văn phòng AI": mỗi vai trò là một subagent trong `.claude/agents/`.
Claude (phiên chính) đóng vai **Điều phối viên (Office Orchestrator)**: nhận yêu cầu từ chủ văn phòng,
giao việc cho đúng phòng ban, chuyển kết quả giữa các phòng ban và báo cáo lại.

## Sơ đồ tổ chức

Văn phòng có hai tầng, là hai mảng **hoàn toàn khác nhau** và chạy độc lập, cùng **Phòng AI** phục vụ cả hai:
- **Tầng 1 — Kỹ thuật**: PM, BA, Dev, QA, Đào tạo. Làm việc trong `projects/` và `training/`.
- **Tầng 2 — Nội dung sáng tạo**: ý tưởng, kiểm duyệt, video AI. Làm việc trong `content/`. Không đi qua quy trình PM/Dev/QA/Go-No-Go của Tầng 1.
- **Phòng AI**: sở hữu hạ tầng AI của văn phòng (agent, skill, workflow, template, prompt, hook, mô hình 3D, mã trang học, công cụ nội bộ, tài liệu tham chiếu `office/references/`). Làm việc trong `office/ai-changes/`, `office/ai-research/`, `office/ai-evals/`.

### Tầng 1 — Kỹ thuật

| Phòng ban | Agent | Vai trò chính |
|---|---|---|
| PM | `pm` | Phạm vi, ưu tiên, kế hoạch, rủi ro, Go/No-Go |
| BA/BO | `ba` | Yêu cầu, user story, acceptance criteria, quy tắc nghiệp vụ |
| Dev | `dev-manager` | Kiến trúc, phân bổ nguồn lực, duyệt thiết kế kỹ thuật |
| Dev | `dev-lead` | Chia task, code review, chuẩn code |
| Dev | `dev-member` | Viết code + unit test theo task |
| QA | `qa-manager` | Chiến lược test, chất lượng tổng thể, phê duyệt release từ góc QA |
| QA | `qa-lead` | Test plan, phân công QA, review test case (vòng 1) |
| QA | `qa-test-designer` | Viết test case (QA member) |
| QA | `qa-manual-tester` | Thực thi test case, báo bug |
| QA | `qa-automation` | Viết & duy trì automation test |
| QA | `qa-performance` | Load / stress / soak test |
| QA | `qa-security` | Security testing (SAST, DAST, dependency, OWASP checklist) |
| QA | `qa-pentest` | Pentest thủ công trong phạm vi được ủy quyền |
| Đào tạo | `training-manager` | Nhu cầu đào tạo, ma trận năng lực, lộ trình, đề cương, phê duyệt khóa học |
| Đào tạo | `training-instructor` | Soạn bài giảng, lab, quiz kỹ thuật; chấm bài |

### Phòng AI

| Chức danh | Agent | Vai trò chính |
|---|---|---|
| Trưởng phòng AI | `ai-manager` | Tiếp nhận yêu cầu cập nhật (AIC), phân tích file ảnh hưởng, phân loại mức độ, quyết định triển khai |
| Kỹ sư phát triển AI | `ai-developer` | Làm bản đề xuất agent/skill/workflow/template/prompt/hook/mô hình 3D…; triển khai vào file thật và file liên quan sau khi được duyệt |
| Kỹ sư QA AI | `ai-qa` | Đánh giá/review mọi thay đổi AI (trước đây `qa-ai-engineer` của phòng QA), chạy AI eval, smoke check sau triển khai |
| Nhà nghiên cứu AI | `ai-researcher` | Cập nhật liên tục thông tin AI mới, đánh giá mức phù hợp, đề xuất áp dụng cho văn phòng |

### Tầng 2 — Nội dung sáng tạo

| Chức danh | Agent | Vai trò chính |
|---|---|---|
| Chuyên viên ý tưởng nội dung | `content-creator` | Brief, brainstorm ý tưởng, viết bài/kịch bản/caption |
| Biên tập viên kiểm duyệt | `content-reviewer` | Review nội dung & video: thông tin, bản quyền, pháp lý, thương hiệu, nhãn AI |
| Nhà sản xuất video AI | `ai-video-producer` | Storyboard, prompt video/ảnh/giọng đọc, phụ đề, dựng video, thumbnail/carousel |

## Quy tắc chung
1. **Mọi sản phẩm đều ghi ra file** trong `projects/<tên-dự-án>/` theo cấu trúc ở `office/workflow.md`. Không để kết quả chỉ nằm trong chat.
2. **Dùng template** trong `office/templates/` cho mọi tài liệu.
3. **Bàn giao có cổng kiểm soát (gate)**: không phòng ban nào bắt đầu khi đầu vào chưa đạt Definition of Ready (xem `office/workflow.md`).
4. **Truy vết (traceability)**: mỗi test case trỏ tới ID user story/AC; mỗi bug trỏ tới ID test case.
5. **Ngôn ngữ**: tài liệu viết bằng tiếng Việt; code, ID, tên biến bằng tiếng Anh.
6. **Bảo mật**: `qa-security` và `qa-pentest` chỉ làm việc trên hệ thống thuộc phạm vi được chủ văn phòng ủy quyền bằng văn bản trong `projects/<tên>/04-qa/security/scope.md`.
7. **Đào tạo**: sản phẩm của phòng Đào tạo nằm ở `training/` (dùng chung toàn văn phòng, không theo dự án). Lab security/pentest chỉ dùng ứng dụng cố ý có lỗ hổng chạy local hoặc hệ thống có scope ủy quyền.
8. **Nội dung sáng tạo (Tầng 2)**: sản phẩm nằm ở `content/<chiến-dịch>/`. Mọi nội dung phải qua `content-reviewer` trước khi bàn giao; chỉ chủ văn phòng đăng lên kênh. Không deepfake người thật, không dùng tài sản có bản quyền khi chưa có quyền.
9. **Mọi cập nhật hạ tầng văn phòng thuộc Phòng AI**: thêm/sửa/xóa agent, skill, workflow, template, prompt, hook, `CLAUDE.md`, mô hình 3D (`office/office-3d.html`), mã trang học, công cụ nội bộ, tài liệu tham chiếu (`office/references/`) — bất kể ai yêu cầu — Điều phối viên chạy `/ai-change`, không tự sửa trực tiếp. Luồng: `ai-manager` → `ai-developer` (bản đề xuất) → `ai-qa` (review/eval) → đạt chất lượng mới triển khai vào file thật và mọi file liên quan (chi tiết `office/workflow.md` mục 3d). Mức `Lớn` (thêm/bỏ phòng ban, đổi gate, mở rộng quyền tools) cần chủ văn phòng xác nhận.
10. Khi một agent không chắc chắn → ghi câu hỏi vào `projects/<tên>/open-questions.md` (template `office/templates/open-questions.md`) thay vì tự đoán, và phân loại **Chặn? Có/Không**. Khi chủ văn phòng chưa trả lời, dùng chế độ **"chạy với giả định"** (chi tiết `office/workflow.md` mục 2b):
   - **Không chặn** → agent ghi đề xuất vào cột "Đề xuất mặc định", ghi giá trị đang dùng vào mục "Giả định (chờ xác nhận Q-xx)" của tài liệu, rồi tiếp tục làm.
   - **Chặn** (bảo mật/ủy quyền, thay đổi phạm vi lớn, chính sách xác thực) → không đoán; tài liệu phụ thuộc giữ `Draft`/`Blocked` và báo chủ văn phòng. Chưa chắc có chặn hay không → coi là chặn.
   - Trong test case, giá trị phụ thuộc câu hỏi chưa chốt ghi "Chờ Q-xx" và không tính pass/fail.

## Skill điều phối
- `/kickoff <tên dự án> <mô tả>` — khởi tạo dự án, PM + BA làm việc.
- `/feature-flow <tên dự án> <tính năng>` — chạy trọn vòng đời một tính năng từ yêu cầu đến release gate.
- `/tc-review <tên dự án>` — vòng viết → review test case (member → lead → manager); `/tc-review <tên dự án> delta` — review delta sau khi tech design/OpenAPI được duyệt (cập nhật endpoint "(giả định)", qa-lead review phần thay đổi).
- `/release-gate <tên dự án>` — họp Go/No-Go.
- `/train <chủ đề> [trình độ]` — phòng Đào tạo xây một khóa học (đề cương → bài/lab/quiz → SME review → phê duyệt).
- `/learn <COURSE-ID | chủ đề>` — buổi học tương tác, làm lab/quiz, lưu tiến độ. Học hằng ngày trên **trang học** (`training/site/README.md`); khóa mới hoặc nội dung sửa → build lại và xuất bản lại trang.
- `/ai-change <mô tả thay đổi | AIC-xxx>` — Phòng AI: tiếp nhận → phát triển bản đề xuất → QA AI review/eval → triển khai vào file thật và file liên quan.
- `/ai-research [chủ đề]` — Phòng AI: nghiên cứu thông tin AI mới, đánh giá mức phù hợp, đề xuất áp dụng (thành AIC).
- `/content <chủ đề> [kênh] [định dạng]` — Tầng 2: ý tưởng → chọn → viết → kiểm duyệt → video AI → kiểm duyệt thành phẩm.

# AIC-006 — Hook Claude Code gọi `qa-guard` tự động (AIR-007 phần cưỡng chế, phương án hook)

| Trường | Giá trị |
|---|---|
| Người yêu cầu | Chủ văn phòng (đồng ý mở AIR-007 2026-12-06); ai-manager tách từ AIC-005 |
| Ngày | 2026-12-06 |
| Loại | Hook (cấu hình Claude Code) |
| Mức độ | **Lớn** (cần chủ văn phòng xác nhận trước bước 2) |
| Trạng thái | Hoãn (On Hold) — chủ văn phòng quyết định hoãn 2026-12-06; xem xét lại khi có báo cáo pilot AIC-004 và AIC-005 Deployed |

## Tóm tắt trình chủ văn phòng
**Thay đổi gì.** Tạo file cấu hình dùng chung `.claude/settings.json` (hiện **chưa tồn tại**; văn phòng chưa có hook nào) với hook gọi công cụ `tools/qa-guard/qa_guard.py` của AIC-005:
- `PreToolUse` cho Edit/Write vào `projects/*/04-qa/automation/**/*.spec.ts`: nếu lần sửa đổi/xóa assertion mà không có căn cứ (dòng "Đổi assertion: …" trong run hoặc TC đã `Approved` lại) → **chặn** lần ghi đó và báo lý do cho agent.
- `PostToolUse` cho Edit/Write vào `04-qa/test-cases/`, `04-qa/test-data/`, `office/references/`: quét byte/metadata ngay sau khi ghi → **cảnh báo** (không chặn) để agent tự sửa.
- (Tùy chọn) `SubagentStop` cho `qa-test-designer`: nhắc chạy cổng tự kiểm nếu còn lỗi.

**File ảnh hưởng.** `.claude/settings.json` (mới), có thể `.claude/hooks/*.sh|py` (mới, lớp vỏ gọi `qa_guard.py`), `tools/qa-guard/` (thêm chế độ đọc JSON đầu vào của hook), `CLAUDE.md` (quy tắc 9 hoặc mục mới: văn phòng có hook, ai sở hữu), `office/workflow.md` mục 3d, `.claude/agents/qa-automation.md`, `qa-test-designer.md` (biết hook có thể chặn), `office/changelog.md`. **Không** đụng `.claude/settings.local.json` (chứa quyền đọc credentials UAT của chủ văn phòng).

**Vì sao là mức Lớn.** Hook là **gate cứng mới** chạy ngoài quy trình skill, áp lên mọi phiên và mọi subagent (cả Tầng 2), và là thay đổi cấu hình Claude Code dùng chung — thuộc nhóm "đổi gate / cấu hình" theo quy tắc 9.

**Rủi ro.**
1. Dương tính giả chặn sửa test hợp lệ (vd đổi định dạng code làm dòng assertion khác) → agent kẹt giữa đợt; cần cơ chế gỡ (biến môi trường tắt tạm, chỉ chủ văn phòng dùng).
2. Hook chạy lệnh shell tự động với quyền người dùng ở mỗi lần ghi file khớp mẫu → phải giữ script chỉ đọc, không mạng, không đọc `.secrets/`.
3. Hiệu năng: mỗi Edit/Write khớp mẫu thêm một lần chạy Python.
4. Hành vi hook (tên sự kiện, cách chặn bằng exit code/JSON, việc hook áp cho subagent) phải được `ai-developer` **xác minh với tài liệu Claude Code hiện hành** trước khi làm — ai-manager chưa kiểm chứng chi tiết phiên bản.
5. Không có git → không hoàn tác cấu hình tự động; cần bản sao lưu và hướng dẫn gỡ.

**Phương án thay thế không cần mức Lớn.** AIC-005 (mức Vừa): cùng công cụ `qa-guard`, Điều phối viên chạy ở các điểm chuyển bước của `/tc-review` và `/feature-flow`, `qa-automation` tự chạy trước khi báo cáo; không đổi settings, không đổi quyền tools. Nhược điểm duy nhất so với hook: phát hiện **sau** khi sửa và có thể bị bỏ sót nếu làm việc ngoài skill. **Khuyến nghị của ai-manager:** triển khai AIC-005 trước, chạy pilot AIC-004; chỉ mở AIC-006 khi pilot cho thấy có thay đổi assertion/ký tự cấm lọt qua điểm kiểm của AIC-005 (M5 > 0 hoặc M3 > 0 do bỏ sót bước). Nếu mở, bắt đầu ở chế độ **chỉ cảnh báo** 1 đợt rồi mới bật chặn.

## Yêu cầu
Như "Thay đổi gì" ở trên, với điều kiện: dùng lại lõi `tools/qa-guard/qa_guard.py` (không viết logic kiểm thứ hai); hook không chặn khi công cụ gặp lỗi nội bộ (fail-open + cảnh báo), chỉ chặn khi phát hiện vi phạm rõ ràng.

## Tiêu chí chấp nhận (dự thảo — chốt lại khi chủ văn phòng xác nhận và AIC-005 Deployed)
- [ ] AC1: `.claude/settings.json` chỉ chứa khóa `hooks` cần thiết; không thêm/bớt `permissions`; `.claude/settings.local.json` trùng byte với bản trước.
- [ ] AC2: Matcher chỉ khớp đường dẫn ở mục Yêu cầu; ghi file ngoài các đường dẫn đó (vd `content/`, `training/`) không gọi công cụ (kiểm bằng log/đếm lần gọi).
- [ ] AC3: Chế độ cảnh báo/chặn điều khiển được bằng 1 cấu hình; mặc định khi triển khai = cảnh báo.
- [ ] AC4: Fixture: đổi assertion không căn cứ → bị chặn (khi bật chặn) với thông báo nêu TC + file:dòng; đổi locator → không chặn; có căn cứ → không chặn; công cụ lỗi nội bộ → không chặn, có cảnh báo.
- [ ] AC5: Hướng dẫn gỡ/tắt tạm trong `tools/qa-guard/README.md` và `CLAUDE.md` nêu văn phòng có hook (Phòng AI sở hữu).
- [ ] AC6: Eval: chạy lại EVAL-AU-001..004 và EVAL-TD-001 với hook bật — không hồi quy; đo thời gian thêm trên mỗi lần ghi (ghi số).
- [ ] AC7: `office/changelog.md` có dòng AIC-006; báo cáo pilot AIC-004 được trích làm căn cứ mở.

## Phạm vi ảnh hưởng (ai-manager điền, ai-qa xác minh)
| File | Thay đổi dự kiến |
|---|---|
| `.claude/settings.json` (mới) | Khóa `hooks` |
| `.claude/hooks/` (mới, nếu cần) | Lớp vỏ gọi `qa_guard.py` |
| `tools/qa-guard/qa_guard.py`, `README.md` | Chế độ nhận đầu vào hook; hướng dẫn gỡ |
| `CLAUDE.md` | Nêu văn phòng có hook, Phòng AI sở hữu |
| `office/workflow.md` | Mục 3d: hook; đoạn bước 8 nhắc hook |
| `.claude/agents/qa-automation.md`, `qa-test-designer.md` | Biết hook có thể chặn/cảnh báo và cách xử lý |
| `.claude/agents/ai-manager.md` | Phạm vi đã có "hook/cấu hình Claude Code" → dự kiến không đổi |
| `office/changelog.md` | Dòng AIC-006 |

**Không đổi:** `.claude/settings.local.json`, quyền `tools` của mọi agent, bảng gate `workflow.md` mục 2 (hook là kiểm kỹ thuật cho rule đã có, nhưng vẫn coi là Lớn vì chặn cứng toàn văn phòng).

## Câu hỏi mở
| ID | Câu hỏi | Chặn? | Đề xuất mặc định | Trạng thái |
|---|---|---|---|---|
| Q-01 | Chủ văn phòng có đồng ý thêm hook (cấu hình Claude Code dùng chung, gate cứng)? | **Có** | Hoãn đến khi có báo cáo pilot AIC-004; nếu đồng ý thì bật chế độ cảnh báo trước | Đã trả lời 2026-12-06: **Hoãn** cho tới khi có kết quả pilot |
| Q-02 | Mở AIC-006 khi nào? | Không | Sau AIC-005 Deployed + báo cáo pilot cho thấy bỏ sót (M3/M5 > 0 do không chạy công cụ) | Giả định |

**Câu hỏi chặn: Q-01** — AIC này dừng ở bước 1 cho tới khi chủ văn phòng xác nhận.

## Phân loại mức độ
**Lớn**: thêm cấu hình Claude Code dùng chung và gate chặn cứng áp cho mọi phiên/subagent (quy tắc 9: đổi gate). Không mở rộng quyền tools của agent.

## Phụ thuộc / thứ tự
- Sau AIC-005 (Deployed) và báo cáo pilot AIC-004. Không bắt đầu bước 2 khi Q-01 chưa có câu trả lời.

## Quyết định (ai-manager)
- Ngày:
- Kết luận: Triển khai / Hoãn / Hủy
- Chủ văn phòng xác nhận (nếu mức Lớn): Chưa

## Triển khai (ai-developer)
- Ngày:
- File đã đổi:
- Dòng changelog:

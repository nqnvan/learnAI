# My AI Office 🏢

Một văn phòng phần mềm gồm các agent AI (Claude Code subagents), mô phỏng đủ các phòng ban PM, BA/BO, Dev, QA và Đào tạo.

## Bắt đầu nhanh
Mở thư mục này bằng Claude Code rồi gõ:

```
/kickoff todo-app Ứng dụng quản lý công việc cá nhân có đăng nhập
/feature-flow todo-app US-001
/tc-review todo-app
/release-gate todo-app v1.0
/train "OWASP Top 10" 101
/learn SEC-101
```

Hoặc gọi trực tiếp một vai trò: *"Nhờ qa-test-designer viết test case cho US-002"*.

## Thành phần
- `CLAUDE.md` — sổ tay vận hành, sơ đồ tổ chức
- `office/workflow.md` — quy trình, gate, RACI, quy ước ID, cấu trúc thư mục dự án
- `office/templates/` — template tài liệu
- `.claude/agents/` — 16 vai trò
- `.claude/skills/` — 6 quy trình điều phối
- `projects/` — sản phẩm của từng dự án
- `training/` — khóa học, ma trận năng lực, tiến độ học tập

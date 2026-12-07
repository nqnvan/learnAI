# Thay đổi AI của văn phòng (AIC)

Mỗi yêu cầu cập nhật hạ tầng AI (agent, skill, workflow, template, prompt, hook, mô hình 3D, trang học, công cụ nội bộ…) là một thư mục `AIC-xxx-<slug>/`, do phòng AI xử lý qua skill `/ai-change`.

```
ai-changes/AIC-001-<slug>/
├── request.md      # ai-manager — yêu cầu, AC, phạm vi ảnh hưởng, quyết định (template ai-change-request.md)
├── proposed/       # ai-developer — bản đề xuất, giữ nguyên đường dẫn gốc
├── dev-notes.md    # ai-developer — thay đổi gì, vì sao, đã tự kiểm tra thế nào
└── review.md       # ai-qa — review từng vòng + smoke check (template ai-change-review.md)
```

## Danh sách
| ID | Tên | Mức độ | Trạng thái | Ngày |
|---|---|---|---|---|
| AIC-000 | Thành lập phòng AI (bootstrap, làm trực tiếp — chưa có quy trình để đi qua) | Lớn | Deployed | 2026-12-06 |
| AIC-001 | [Checklist thiết kế test case + metadata automation (AIR-001, AIR-002)](AIC-001-qa-test-design-checklist/request.md) | Vừa | Deployed — smoke check đạt | 2026-12-06 |
| AIC-002 | [Chuẩn automation + rule tự sửa test có kiểm soát (AIR-003)](AIC-002-qa-automation-standards/request.md) | Vừa | Deployed — smoke check đạt | 2026-12-06 |
| AIC-003 | [Việc tồn sau AIC-001/002: eval bổ sung, rubric, bằng chứng run, quarantine trong sign-off (AIR-008)](AIC-003-qa-followups-aic001-002/request.md) | Vừa | Deployed — smoke check đạt (2026-12-06); việc tồn L-13 → AIC-005 | 2026-12-06 |
| AIC-004 | [Pilot đo hiệu quả QA trên vending-machine (AIR-007)](AIC-004-qa-pilot-metrics-vending-machine/request.md) | Vừa | Deployed — smoke check đạt (2026-12-06); pilot bắt đầu 2026-12-06, hạn 2027-01-05; việc tồn m-7 → AIC-005 | 2026-12-06 |
| AIC-005 | [Công cụ kiểm tra `tools/qa-guard/`: quét byte, metadata TC, assertion (AIR-007, L-07)](AIC-005-qa-guard-script/request.md) | Vừa | Deployed — smoke check đạt (2026-12-07) (ai-qa Approved sau vòng 2 + lượt sửa M2-1 được chủ văn phòng đồng ý; ai-manager quyết định Triển khai 2026-12-07; đã đóng L-07 phần quét byte của AIC-001, L-13 của AIC-003, m-7 của AIC-004); gồm IN-01…IN-09 (AC18 L-13, AC19 m-7); việc tồn m2-1…m2-4, ĐX-1/ĐX-2 → `office/ai-research/README.md`; việc phòng QA: 9 lỗi byte `vending-machine/04-qa/test-data/unicode-strings.md` | 2026-12-06 |
| AIC-006 | [Hook Claude Code gọi qa-guard tự động (AIR-007)](AIC-006-qa-guard-hooks/request.md) | Lớn | Hoãn — chủ văn phòng quyết định 2026-12-06, chờ kết quả pilot AIC-004 | 2026-12-06 |

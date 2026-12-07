# Nghiên cứu AI

Nơi `ai-researcher` lưu các đợt nghiên cứu thông tin AI mới (`YYYY-MM-DD-<chủ-đề>.md`, phát hiện mã `AIR-xxx`). Chạy bằng `/ai-research [chủ đề]`.

## Các đợt nghiên cứu
| Ngày | Chủ đề | File | Số phát hiện | Đề xuất áp dụng |
|---|---|---|---|---|
| 2026-12-06 | Bộ skill QA antigravity-testing-kit | [2026-12-06-antigravity-testing-kit.md](2026-12-06-antigravity-testing-kit.md) | 6 (AIR-001…006) | AIR-001, 002, 003 |

## Radar công nghệ
| Mục | Vòng (Áp dụng / Thử nghiệm / Theo dõi / Bỏ qua) | Lý do | AIR | Cập nhật |
|---|---|---|---|---|

## Đề xuất chờ mở AIC
| AIR | Đề xuất | Phòng ban hưởng lợi | Mức độ dự kiến | AIC |
|---|---|---|---|---|
| AIR-001 | Checklist validation 15 loại trường + tình huống nâng cao | QA (qa-test-designer, qa-lead) | Vừa | AIC-001 (Deployed 2026-12-06) |
| AIR-002 | Cổng tự kiểm 5 tiêu chí + metadata automation trên TC | QA (qa-test-designer, qa-lead, qa-automation) | Vừa | AIC-001 (Deployed 2026-12-06) |
| AIR-003 | Chuẩn automation + rule tự sửa test có kiểm soát (tối đa 3 vòng, phân loại trước khi sửa) | QA (qa-automation, qa-lead) | Vừa | AIC-002 (Deployed 2026-12-06) |
| AIR-007 | Cưỡng chế rule QA bằng hook/script (vd chặn sửa assertion/kết quả mong đợi khi không kèm bug report) + đo hiệu quả thật (tỉ lệ TC bị trả review, flaky rate, bug lọt) qua pilot trên 1 dự án. Chủ văn phòng đồng ý 2026-12-06; mở sau khi AIC-001/002 Deployed | QA, Phòng AI | Vừa (Lớn nếu thêm hook mới) | AIC-004 (pilot, Deployed 2026-12-06 — chờ smoke check; pilot đến 2027-01-05), AIC-005 (script, Deployed — smoke check đạt 2026-12-07), AIC-006 (hook, Lớn — Hoãn, chờ kết quả pilot) — mở 2026-12-06 |
| AIR-008 | Việc tồn sau AIC-001/002 (AIC-001 L-07: chạy lại EVAL-TD-001 sau triển khai, có thể thêm quét byte vào cổng tự kiểm tiêu chí 3 + mở rộng rubric R3; AIC-002 L-10: bằng chứng trích trong run phải là file tồn tại và được giữ; L-11: rubric G4 kiểm đường dẫn/đủ bảng run; L-12: thêm EVAL-AU-004 cho rule 7e; L-09: test quarantine/Blocked vào QA sign-off). Chi tiết mục "Việc tồn / theo dõi" trong `request.md` của AIC-001, AIC-002 | QA | Nhỏ/Vừa | AIC-003 (Deployed 2026-12-06 — chờ smoke check; phần quét byte của L-07 → AIC-005, đã đóng — AIC-005 Deployed 2026-12-07) — mở 2026-12-06 |
| AIR-007 (việc tồn AIC-005) | Sửa nhỏ `tools/qa-guard/` + chuẩn automation: m2-1 (A10/A11 bắt `page.setContent`, ghi giới hạn truy cập ngoặc vuông/bí danh của `test.skip`), m2-2 (chuẩn 7e yêu cầu annotation `quarantine` + hạn `YYYY-MM-DD`), m2-3 (B06 thêm dạng escape `x` 2 hex và `U` hoa 8 hex, mức Cảnh báo), m2-4 (`--accept` từ chối khi có A12). Chi tiết mục "Việc tồn / theo dõi" trong `request.md` của AIC-005 | QA (qa-automation, qa-lead), Phòng AI | Nhỏ/Vừa | Chưa mở — đề xuất gộp một AIC sau khi AIC-005 Deployed |
| AIR-001 (đề xuất từ review AIC-005) | Checklist File Upload: yêu cầu tệp mẫu đúng chữ ký định dạng (magic bytes); quy tắc mục checklist áp dụng nhưng không có TC phải ghi lý do bỏ. Chi tiết ĐX-1, ĐX-2 trong `request.md` của AIC-005 | QA (qa-test-designer, qa-lead) | Vừa | Chưa mở — có thể gộp với việc tồn AIC-005 ở dòng trên |

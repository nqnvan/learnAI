# Pilot qa-vending-machine — đo hiệu quả quy trình QA (AIC-004, AIR-007)

## Mục tiêu
AIC-001 (checklist thiết kế TC, metadata automation, cổng tự kiểm), AIC-002 (chuẩn automation, rule tự sửa có kiểm soát), AIC-003 (bằng chứng run, quarantine trong sign-off) và AIC-005 (công cụ `qa-guard`) đổi cách phòng QA viết TC và automation nhưng chưa có số liệu chứng minh hiệu quả. Pilot lấy **baseline** từ dữ liệu sẵn có của `projects/vending-machine` (2026-12-06, trước khi các thay đổi được áp vào dự án) và đo lại sau thay đổi, để kết luận giữ/chỉnh/bỏ từng rule và quyết định có cần AIC-006 (hook) hay không.

## Phạm vi
| Mục | Giá trị |
|---|---|
| Dự án | `projects/vending-machine` (dự án duy nhất có review 2 vòng + thực thi thật — Q-01 AIC-004) |
| Chủ trì | `ai-qa` (đo, viết báo cáo); Điều phối viên ghi `log.md` (M8) |
| Bắt đầu | 2026-12-06 (ngày AIC-004 `Deployed`; baseline đã chốt với dữ liệu 2026-12-06); hạn 30 ngày: 2027-01-05 |
| Kết thúc | Khi AIC-003 **và** AIC-005 đã `Deployed` **và** dự án đã chạy ≥ 1 đợt `/tc-review` + ≥ 1 đợt thực thi (bước 8); hoặc khi hết **30 ngày** kể từ ngày bắt đầu — tùy cái nào đến trước (Q-05 AIC-004) |
| Đầu ra khi kết thúc | `report-<ngày>.md`: so từng chỉ số với `baseline.md`, kết luận giữ/chỉnh/bỏ từng rule (AIC-001, 002, 003, 005), đề xuất có cần AIC-006 hay không (đặc biệt: bằng chứng `qa-guard` bị bỏ sót khi chạy bằng skill) |
| Không làm | Không sửa file trong `projects/vending-machine/`; không ép phòng QA làm automation vì pilot (Q-02); không đổi template dùng chung để đo |

## Bộ chỉ số
| Mã | Chỉ số | Công thức | Nguồn |
|---|---|---|---|
| M1 | Tỉ lệ TC bị trả review | Số TC có nhận xét `Changes Requested` (vòng 1 + vòng 2) / số TC được review trong đợt | `04-qa/reviews/*.md` |
| M2 | Tỉ lệ TC bị reviewer sửa trực tiếp | Số TC reviewer ghi "đã sửa" thay vì trả về / số TC được review | `04-qa/reviews/*.md` (baseline: lead review 2026-12-06 sửa trực tiếp nhiều TC) |
| M3 | Vi phạm cổng tự kiểm phát hiện sau `In Review` | Số lỗi reviewer nêu thuộc 5 tiêu chí cổng tự kiểm (ID, bước↔kết quả, dữ liệu/escape, độ phủ trường, metadata) | `04-qa/reviews/*.md`, mục `## Tự kiểm` của `_traceability.md` |
| M4 | Flaky rate | Số test automation có ≥ 1 lần fail trong `--repeat-each` mà sau đó pass không đổi code / tổng test automation đã chạy | `04-qa/execution/run-*.md`, annotation `quarantine` trong `04-qa/automation/` |
| M5 | Thay đổi assertion không có căn cứ | Số lần spec bị đổi assertion/kết quả mong đợi mà không có bug report hoặc ghi chú phân loại | Báo cáo của công cụ AIC-005 (khi đã triển khai); trước đó: N/A |
| M6 | Bug lọt (proxy) | Số phát hiện trong thực thi **không** trỏ tới TC `Approved` nào (quan sát ngoài TC) / tổng phát hiện; sau release: bug do chủ văn phòng/người dùng báo sau Go | `04-qa/execution/*.md`, `04-qa/bugs/BUG-*.md`, `05-release/` |
| M7 | Tuân thủ cấu trúc đầu ra | Có/không: kết quả ở `run-<ngày>.md` theo `execution-run.md`; bug ở `bugs/BUG-*.md` theo `bug-report.md`; bằng chứng trích dẫn tồn tại | Glob `04-qa/` |
| M8 | Thời gian/chi phí | Thời gian (bắt đầu/kết thúc) và số vòng của mỗi bước QA (viết TC, review 1, review 2, thực thi, automation); số lượt gọi subagent; token/chi phí **nếu** phiên cung cấp được | Nhật ký pilot do Điều phối viên ghi (`log.md`) |

Quy tắc đếm cố định của M1–M7 (cách nhận TC, từ khóa M3, dòng nào là "phát hiện" ở M6, 3 kiểm của M7) ghi ở `tools/qa-metrics/README.md` mục "Quy tắc đếm"; baseline và mọi lần đo sau dùng **cùng** quy tắc. Mọi điều chỉnh tay phải ghi file, dòng, lý do trong báo cáo, tách khỏi số do công cụ in.

## Cách đo
1. **Đo một đợt** (sau mỗi đợt `/tc-review` hoặc thực thi trong thời gian pilot): `python3 -I tools/qa-metrics/collect.py projects/vending-machine` (chỉ đọc, xem `tools/qa-metrics/README.md`). Lưu đầu ra vào báo cáo; M5 lấy từ `python3 -I tools/qa-guard/qa_guard.py assertions projects/vending-machine` khi AIC-005 đã triển khai (công cụ đó in báo cáo, không phải công cụ thu thập này).
2. **M8**: đọc `log.md`; cộng thời gian, số vòng, số lượt subagent theo bước; chi phí chỉ khi phiên trả về (Q-03).
3. **Đợt so sánh**: M1–M3 chỉ tính trên TC viết/review **sau** ngày bắt đầu: chạy thêm `python3 -I tools/qa-metrics/collect.py projects/vending-machine --since <ngày bắt đầu>` (lọc file review có ngày đầu tên ≥ ngày bắt đầu, mẫu số = TC có ID trong các file đó; giới hạn: không mở rộng dải ID — xem README công cụ mục Giới hạn); TC cũ của baseline ghi riêng. M6: so cùng quy tắc công cụ và nêu khoảng độ nhạy như `baseline.md` đoạn "Độ nhạy M6". M4, M5: dự án chưa có automation → ghi `N/A`; có thể dẫn kèm số liệu từ eval `office/ai-evals/qa-automation/` nhưng phải ghi rõ "môi trường giả, không phải số liệu dự án" (Q-02).
4. **Báo cáo kết thúc** `report-<ngày>.md`: bảng chỉ số (baseline / đợt / chênh lệch), M8 tổng hợp, nhận xét từng rule, kết luận giữ/chỉnh/bỏ, đề xuất AIC-006 có/không kèm bằng chứng. Thêm dòng vào bảng "Pilot đã kết thúc" của `../README.md` và đổi trạng thái pilot.

## Giả định (chờ xác nhận — từ `request.md` AIC-004)
- Q-01: dự án pilot là `projects/vending-machine`.
- Q-02: chưa có automation → M4/M5 = `N/A`; số liệu eval chỉ tham khảo, ghi rõ không phải số liệu dự án.
- Q-03: chi phí token/tiền ghi nếu phiên/subagent trả về; không có thì chỉ thời gian + số lượt subagent + số vòng.
- Q-04: chưa release → M6 dùng proxy (phát hiện ngoài TC Approved); có Go/No-Go thì thêm M6b.
- Q-05: kết thúc theo điều kiện ở mục Phạm vi hoặc tối đa 30 ngày kể từ AIC-004 `Deployed`.

## File
- `baseline.md` — baseline 2026-12-06 (M1–M8), bằng chứng từng giá trị.
- `log.md` — nhật ký M8 do Điều phối viên ghi.
- `report-<ngày>.md` — mỗi lần đo/báo cáo kết thúc (ai-qa).

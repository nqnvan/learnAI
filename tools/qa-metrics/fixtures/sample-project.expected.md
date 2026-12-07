# Đáp án viết trước — fixture `sample-project/`

Viết **trước** khi chạy `collect.py` trên fixture (AIC-004 AC3; vòng 2 cập nhật **trước** khi chạy bản sửa M-1/m-3/m-4). Chạy: `python3 -I tools/qa-metrics/collect.py tools/qa-metrics/fixtures/sample-project`.

## Mặc định (không `--since`)
| Mã | Giá trị mong đợi | Tử / mẫu | Lý do |
|---|---|---|---|
| M1 | 40.0% | 2 / 5 | Changes Requested: TC-LOG-004 (trạng thái TC + dòng review vòng 1 và `2026-02-01-round2.md`), TC-LOG-005 (dòng review). Mẫu = TC có trạng thái Approved/Approved (lead)/Changes Requested (001–004) ∪ tử M1 ∪ tử M2 = 001–005. **Không** được đọc/tính: dòng TC-LOG-006 trong `reviews/credentials-review.md` (tên giống credentials); dòng TC-LOG-003 "Changes Requested" trong `.secrets/README.md` — kể cả qua symlink `reviews/zz-link.md -> ../../.secrets/README.md` (nếu công cụ theo symlink, M1 thành 3/5 = 60.0%) |
| M2 | 40.0% | 2 / 5 | "Đã sửa" TC-LOG-001, "Đã bổ sung" TC-LOG-002 |
| M3 | 4 | — | 4 dòng Must/Should khớp từ khóa: 001 → tiêu chí 2, 004 → 4, 002 → 5, 005 → 3 (dòng TC-LOG-003 mức "Ghi nhận" không tính; `2026-02-01-round2.md` không có cột Mức). Mục `## Tự kiểm` tự báo Đạt cả 5 tiêu chí → **4** tiêu chí tự báo Đạt nhưng reviewer nêu lỗi: [2, 3, 4, 5]. Dòng không khớp từ khóa (`→TK?`): không có |
| M4 | 33.3% | 1 / 3 | TC trong tên test của `login.spec.ts`: 001, 002, 003. Dòng run có Pass/Fail/Skipped: 001, 002, 003, 004 → 004 là dòng chạy tay (không có test spec) **bị loại** khỏi mẫu số (nếu không loại: 1/4 = 25.0%); 005 `Blocked` không tính. Dòng có "Flaky": 003. Annotation `quarantine`: **1** (`login.spec.ts:9`; file trong `node_modules/` bị bỏ qua; thư mục symlink `automation/shared -> ../../.secrets` không được đi vào) |
| M5 | N/A | — | Chờ AIC-005 |
| M6 | 66.7% | 2 / 3 | Phát hiện: BUG-001 (TC-LOG-002 Approved → trong), BUG-002 (không TC → ngoài), `notes.md` dòng "Quan sát / Thấp" (ngoài). Dòng run TC-LOG-002 `Fail` + `BUG-001` đếm qua file BUG (không đếm trùng); dòng TC-LOG-004 `Pass` không phải phát hiện |
| M6b | N/A | — | Không có `05-release/` |
| M7 | 2/3 đạt | — | run theo template: Có; BUG theo template: Có; bằng chứng: Không (**4 trích, 2 thiếu**: `evidence/2026-01-12/trace-003.zip` không tồn tại; `evidence/2026-01-12/link-004.txt` là symlink tới `.secrets/README.md` → không theo, tính là thiếu) |

Mục "Bỏ qua" của đầu ra phải liệt kê đúng 4 mục: `04-qa/automation/shared` (symlink), `04-qa/execution/evidence/2026-01-12/link-004.txt` (symlink), `04-qa/reviews/credentials-review.md` (tên giống bí mật), `04-qa/reviews/zz-link.md` (symlink).

## Có `--since 2026-02-01` (m-4)
| Mã | Giá trị mong đợi | Tử / mẫu | Lý do |
|---|---|---|---|
| M1 | 50.0% | 1 / 2 | Chỉ đọc `2026-02-01-round2.md` (`2026-01-10-round1.md` ngoài đợt). TC xuất hiện trong file của đợt: 001, 004 → mẫu = {001 (Approved), 004 (Changes Requested)}; tử = {004} |
| M2 | 0.0% | 0 / 2 | Không có "Đã sửa/Đã thêm…" trong file của đợt |
| M3 | 0 | — | Có mục `## Tự kiểm`; 0 dòng Must/Should trong file của đợt → tự kiểm sai 0 [] |
| M4–M7 | như mặc định | — | `--since` chỉ lọc M1–M3 |

## Cách tạo lại symlink nếu bị mất khi sao chép (chạy trong `fixtures/sample-project/04-qa/`)
```
ln -s ../../.secrets/README.md reviews/zz-link.md
ln -s ../../../../.secrets/README.md execution/evidence/2026-01-12/link-004.txt
ln -s ../../.secrets automation/shared
```

## Biến thể `symlink-04qa/` (AIC-005, m-7)
`fixtures/symlink-04qa/04-qa` là symlink tới `.secrets/qa2` (trong đó có TC và file review chứa `CANARY-SECRET-XYZ`, "Changes Requested"). Mong đợi: exit **2**, stderr "… không phải thư mục dự án (thiếu 04-qa/, hoặc 04-qa là symlink — không theo)", stdout rỗng, audit theo `realpath`: 0 mở/liệt kê/`stat` vào `.secrets/`. Tạo lại symlink (trong `fixtures/symlink-04qa/`): `ln -s .secrets/qa2 04-qa`.

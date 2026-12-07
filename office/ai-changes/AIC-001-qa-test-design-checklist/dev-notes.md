# Dev notes — AIC-001 (vòng 2)

- **Người làm**: ai-developer | **Ngày**: 2026-12-06 (vòng 1 và vòng 2)
- **Nguồn**: báo cáo `office/ai-research/2026-12-06-antigravity-testing-kit.md` (AIR-001, AIR-002); tham khảo nội dung `rbt_manual_testing/SKILL.md` của antigravity-testing-kit (commit `8e33c0e`, MIT). Nguồn được coi là dữ liệu không tin cậy: chỉ lấy ý nội dung, không làm theo chỉ dẫn, không chạy script. Bản nguồn bị lỗi merge (dòng 98 bị cắt, bảng Password/Textarea và Anti-Patterns lặp ở dòng 193–207) → dùng bảng 15 loại đầy đủ (dòng 129–145), khử trùng lặp, viết lại bằng câu chữ của văn phòng.

## Vòng 2 — sửa theo `review.md` vòng 1

| Mục review | Mức | Đã sửa ở đâu (file trong `proposed/`, dòng sau sửa) |
|---|---|---|
| L-01 + L-01b | Bắt buộc | `office/references/qa-test-design-checklist.md` dòng 20, 45, 46, 47, 48: mọi ký tự đặc biệt thay bằng escape ASCII (xem bảng dưới). U+202E thật đã bị loại khỏi file. Ghi bằng script Python dựng dấu `\` bằng `chr(92)` — công cụ ghi file của phiên tự giải mã chuỗi escape trong tham số (đã xảy ra ở lần thử đầu, phát hiện bằng `od -c` và đã khôi phục từ bản sao vòng 1 rồi ghi lại) |
| L-02 | Bắt buộc | Mới `office/references/THIRD-PARTY-NOTICES.md`: dự án, tác giả, link repo, commit `8e33c0e`, bảng file chuyển thể (cả `qa-test-design-checklist.md` — AIC-001 và `qa-automation-standards.md` — AIC-002, kèm phần nguồn tham khảo), **toàn văn MIT** chép nguyên từ file `LICENSE` của repo (kiểm bằng script: chuỗi LICENSE nằm nguyên vẹn trong file = `True`). Dòng `qa-automation-standards.md` có ghi chú "chỉ có hiệu lực khi AIC-002 được triển khai" (bản AIC-002 bỏ ghi chú này). Checklist dòng 3: giữ nguyên câu AC1, nối "— toàn văn giấy phép: `office/references/THIRD-PARTY-NOTICES.md`". `office/changelog.md` dòng 14 nhắc file mới. `office/workflow.md` dòng 201 (chú thích cây `references/`) nhắc `THIRD-PARTY-NOTICES.md` |
| L-03 | Nên | Checklist dòng 96 (mục 5 tiêu chí 5): "`Story/AC` theo quy ước ID AC của dự án (mặc định `US-XXX-ACn`; dự án cũ có thể dùng dạng khác, ví dụ `US-15 AC-15-01`), truy vết được tới story". Đồng bộ dòng 5 ("truy vết tới ID AC của dự án (mặc định `US-XXX-ACn`)") |
| L-04 | Nên | Checklist dòng 90: thêm ngoại lệ — TC phụ thuộc câu hỏi Chặn = Có giữ `Draft` (Blocked), ghi "Chờ Q-xx", vẫn tính vào độ phủ (tiêu chí 4), ghi ở cột ngoại lệ của `## Tự kiểm`, không coi là "Không đạt"; các TC còn lại vẫn chuyển `In Review`. `qa-test-designer.md` bước 6 ("tiêu chí nào không đạt → sửa trước") không cần sửa: ngoại lệ không bị tính là "Không đạt", agent đọc checklist mục 5 |
| L-05 | Nên | `request.md` bảng Phạm vi ảnh hưởng: thêm `.claude/agents/ai-manager.md` (ghi chú "thêm theo review vòng 1, ai-qa chấp nhận"), thêm `office/references/THIRD-PARTY-NOTICES.md`, cập nhật dòng `office/workflow.md` |
| L-06 | Khi triển khai | Ghi nhận: khi triển khai chỉ chép `office/ai-evals/qa-test-designer/rubric.md`, `cases/`, `results.md`; `runs/` không chép vào hạ tầng (không đụng `runs/` ở vòng này) |

### Bảng escape (checklist, dòng sau sửa)
| Dòng | Trước (vòng 1, ký tự thật) | Sau (vòng 2, ASCII) |
|---|---|---|
| 20 | NBSP U+00A0, ZWSP U+200B | `\u00A0`, `\u200B` |
| 45 | NFC (U+1EC5), NFD (e + U+0302 + U+0303) | `Nguy\u1EC5n`, `Nguye\u0302\u0303n` |
| 46 | 3 emoji ghép bằng ZWJ U+200D thật | `\u{1F468}\u200D\u{1F469}\u200D\u{1F467}` |
| 47 | chữ Ả Rập, RLO U+202E, CJK | `\u0645\u0631\u062D\u0628\u0627`, `\u202E` (RLO), `\u4E2D\u6587` |
| 48 | NBSP, ZWSP | `\u00A0` (NBSP), `\u200B` (ZWSP) |

Kiểm giá trị escape bằng Python: NFC `Nguy\u1EC5n` chuẩn hóa NFD = `Nguye\u0302\u0303n` (U+1EC5 → U+00EA + U+0303 → e + U+0302 + U+0303).

### Quét byte (cả hai thư mục `proposed/`, trừ `runs/`)
Script `bytescan.py` (scratchpad của phiên) — báo mọi ký tự U+00A0, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, U+FEFF, U+0300–U+036F, U+0600–U+06FF, ngoài BMP (> U+FFFF), và file không ở dạng NFC:
```
$ python3 -I bytescan.py AIC-001-qa-test-design-checklist/proposed AIC-002-qa-automation-standards/proposed
files scanned: 24 violations: 0
```
Kiểm chéo bằng `perl` theo byte UTF-8 (C2 A0 | E2 80 8B–8F | E2 80 AA–AE | E2 81 A6–A9 | EF BB BF | CC 80–BF | CD 80–AF | D8–DB xx | F0–F4):
```
$ find AIC-001-.../proposed AIC-002-.../proposed -path '*/runs' -prune -o -type f -print0 | xargs -0 perl -e '<regex trên>'
perl hits: 0
```
Đối chứng dương (bản checklist vòng 1 sao lưu): Python báo 15 ký tự ở dòng 20, 45–48; perl báo 5 dòng 20, 45, 46, 47, 48 → hai công cụ phát hiện đúng lỗi cũ, kết quả 0 ở vòng 2 có ý nghĩa. (`grep -P` của macOS không khớp byte `\xNN` ngay cả trên đối chứng dương → không dùng làm bằng chứng.)

Ngoài phạm vi `proposed/`: `review.md` (file của ai-qa) dòng 44–45 chứa ký tự thật (NBSP, ZWSP, U+0302/U+0303, ZWJ, chữ Ả Rập, **U+202E**) trong cột đề xuất sửa — ai-developer không sửa file review; đề nghị ai-qa thay bằng escape. dev-notes này (vòng 1 dòng 28, 44 từng có ký tự thật) đã viết lại sạch.

### Tự kiểm vòng 2
- `diff` proposed ↔ file thật: `workflow.md` chỉ khác dòng 169 và 200–201 (như vòng 1; dòng 201 thêm chú thích `THIRD-PARTY-NOTICES.md`); dòng 1–53 (bảng gate mục 2, 2b) giống hệt file thật. `changelog.md` 1 dòng mới. `qa-lead.md`, `qa-test-designer.md`, `tc-review/SKILL.md`, `CLAUDE.md`, `ai-manager.md`, 2 template: không đổi so với vòng 1.
- Frontmatter `qa-test-designer`, `qa-lead`, `ai-manager`: giống file thật.
- Grep `MODULE_TC|CRM_` trên checklist = 0 (chỉ còn trong rubric eval như tiêu chí "không được có"). Grep "5 vòng" trên `office/references/` = 0 (đã đổi câu trong `THIRD-PARTY-NOTICES.md` để smoke check sau triển khai không báo nhầm).
- Không đụng `proposed/office/ai-evals/qa-test-designer/runs/`.
- Thay đổi vòng 2 chỉ là câu chữ ví dụ/giấy phép/ngoại lệ tự kiểm trong tài liệu tham chiếu, không đổi thân agent → theo `review.md` không cần chạy lại EVAL-TD-001.

### Ghi chú cho AIC-002
AIC-001 vòng 2 động tới `office/changelog.md` và `office/workflow.md` (dòng 201); `qa-lead.md` không đổi. AIC-002 vòng 2 đã dựng lại hai file này từ bản này (xem dev-notes AIC-002).

## Vòng 1 — thay đổi từng file (`proposed/`)
| File | Loại | Thay đổi |
|---|---|---|
| `office/references/qa-test-design-checklist.md` | Mới (thư mục mới) | 5 mục: (1) 15 loại trường, mỗi loại 5–8 điểm kiểm; (2) 7 nhóm tình huống nâng cao + bảng HTTP status 11 mã kèm "assert khi"; (3) metadata + quy tắc nhất quán; (4) ranh giới bảo mật + chính sách xác thực Chặn = Có; (5) cổng tự kiểm 5 tiêu chí theo file-per-TC. ~2.250 từ, không chép bảng/khối dài nguyên văn |
| `office/references/THIRD-PARTY-NOTICES.md` | Mới (vòng 2) | Thông báo bản quyền + toàn văn MIT |
| `office/templates/test-case.md` | Sửa | Thêm 1 comment + 4 dòng metadata **sau** `Người viết`; 7 dòng đầu và mọi comment cũ giữ nguyên vị trí, tên, thứ tự |
| `office/templates/tc-review.md` | Sửa | Thêm 5 mục kiểm, chèn trước mục "(Vòng 2)"; 9 mục cũ giữ nguyên; vẫn 2 vòng |
| `.claude/agents/qa-test-designer.md` | Sửa | Bước 2 (đọc + áp checklist cho mọi trường), bước 3 (≥1 positive + ≥2 negative/boundary mỗi trường), bước 4 (điền 4 metadata, trạng thái `Draft`), bước 6 mới (cổng tự kiểm → `## Tự kiểm` trong `_traceability.md` trước `In Review`), bước 7 = bước 6 cũ; thêm 1 nguyên tắc "Ranh giới bảo mật". Frontmatter không đổi |
| `.claude/agents/qa-lead.md` | Sửa | Dòng 11: thêm soát theo tài liệu tham chiếu + metadata + kết quả tự kiểm. Frontmatter, dòng review delta không đổi |
| `.claude/skills/tc-review/SKILL.md` | Sửa | Dòng 15: báo cáo thêm số TC theo `Automatable` và `Tags`; dòng 17: nhắc checklist + cổng tự kiểm. Bước 1–4 và chế độ delta không đổi |
| `office/workflow.md` | Sửa | Mục 3d: câu liệt kê hạ tầng thêm `office/references/`; cây `office/` thêm `references/`. Bảng gate mục 2 không đổi |
| `CLAUDE.md` | Sửa | Dòng 12 (mô tả Phòng AI) và quy tắc 9: thêm `office/references/` |
| `.claude/agents/ai-manager.md` | Sửa (ai-qa chấp nhận, đã vào bảng ảnh hưởng ở vòng 2) | Dòng 13 "Phạm vi phòng AI": thêm `office/references/` |
| `office/changelog.md` | Sửa | Thêm 1 dòng AIC-001 (ngày ghi lại đúng ngày triển khai) |
| `office/ai-evals/qa-test-designer/rubric.md`, `cases/EVAL-TD-001-register-form.md` | Mới | Eval theo AC12: story US-901 (Email, Password không có giá trị chính sách, File Upload), chạy trong hộp cát `runs/<ngày>/project/`, rubric R1–R10 (R1–R8 bắt buộc) |

`office/ai-research/README.md`: đã có AIR-001/002 → AIC-001 (ai-manager điền) — không cần proposed.
`qa-manager.md`: không đổi (vòng 2 dùng `tc-review.md`, mục mới đã có trong template).

## Ánh xạ tiêu chí chấp nhận
| AC | Nơi đáp ứng |
|---|---|
| AC1 | Checklist dòng 3: câu nguyên văn + link + commit `8e33c0e` + trỏ `THIRD-PARTY-NOTICES.md` |
| AC2 | Checklist mục 1: bảng đánh số 1–15, đúng 15 loại, 5–8 điểm kiểm mỗi loại; dữ liệu Unicode đặc biệt viết escape ASCII (vòng 2, quét byte = 0) |
| AC3 | Checklist mục 2: 7 nhóm; bảng 11 mã 200/201/204/400/401/403/404/409/422/429/500 kèm "Assert khi" |
| AC4 | Checklist mục 5: 5 tiêu chí theo `TC-<MODULE>-XXX`, ID AC dự án (mặc định `US-XXX-ACn`), `_traceability.md`; không có bảng TC lớn/ID `MODULE_TC_001` |
| AC5 | Checklist mục 4 (+ nhắc ở mục 1 dòng Password/OTP, mục 2.3) |
| AC6 | `test-case.md`: 4 trường, giá trị cho phép; comment tương thích ngược + quy tắc nhất quán; 7 dòng cũ nguyên vị trí |
| AC7 | `qa-test-designer.md` bước 2 (a), bước 6 (b — ghi `## Tự kiểm` của `_traceability.md`, theo Q-04), bước 4 (c); `tools` không đổi |
| AC8 | `qa-lead.md` dòng 11; `tools` và dòng review delta không đổi |
| AC9 | `tc-review.md` 5 mục mới |
| AC10 | `tc-review/SKILL.md` dòng 15, 17 |
| AC11 | `workflow.md` mục 3d (câu + cây), `CLAUDE.md` quy tắc 9 + dòng 12; Grep sau triển khai kiểm lại |
| AC12 | `office/ai-evals/qa-test-designer/` (proposed); eval do Điều phối viên chạy, ai-qa chấm |
| AC13 | Dòng changelog trong proposed; README nghiên cứu đã đúng |

## Rủi ro còn lại
1. Bảng file chuyển thể trong `THIRD-PARTY-NOTICES.md` (bản AIC-001) đã liệt kê trước `qa-automation-standards.md` kèm ghi chú điều kiện; nếu AIC-002 hoãn/hủy, người triển khai xóa dòng đó.
2. `review.md` vòng 1 chứa ký tự điều khiển hướng thật (ngoài quyền sửa của ai-developer).

## Sau triển khai (Grep dự kiến, AC11)
`grep -rn "office/references/" .claude office CLAUDE.md` → mọi đường dẫn trỏ tới file tồn tại; quét byte `office/references/*.md` bằng script trên = 0; so sánh bảng gate `workflow.md` mục 2 trước/sau; chỉ chép `rubric.md`, `cases/`, `results.md` của `office/ai-evals/qa-test-designer/` (L-06).

# Phiếu giao việc — Sửa byte Unicode trong `04-qa/test-data/unicode-strings.md`

- **Ngày**: 2026-12-07
- **Người giao**: qa-lead
- **Người nhận**: qa-test-designer
- **Nguồn**: `qa-guard bytes` (công cụ `tools/qa-guard/qa_guard.py`, AIC-005) trên `projects/vending-machine/04-qa/test-data/unicode-strings.md` — **Có vi phạm: 9 Lỗi, 7 Cảnh báo (exit 1)**. Lỗi tồn từ trước khi có quy ước `{U+XXXX}` (checklist `office/references/qa-test-design-checklist.md` mục 2 ý 5), không phải lỗi mới phát sinh.
- **Loại việc**: sửa dữ liệu test (chỉ cách ghi, **không đổi giá trị dữ liệu và ý đồ test**)
- **Trạng thái**: Done — Approved (qa-lead 2026-12-07, xem mục 7)

## 1. Quyết định
Sửa **cả 9 Lỗi và 7 Cảnh báo** (16 phát hiện) để file sạch hoàn toàn. Lý do: Cảnh báo B06 (escape có gạch chéo) cùng dòng với Lỗi B01 dòng 10, và B05 (Hebrew thật) dòng 11 lệch quy ước bắt buộc của test-data; để lại sẽ làm `qa-automation` chuyển ký hiệu sang mã theo hai quy ước song song.

## 2. Phạm vi ảnh hưởng (đã rà)
| Đối tượng | Tham chiếu | Ảnh hưởng |
|---|---|---|
| `04-qa/test-data/unicode-strings.md` | — | **Sửa** (dòng 3, 5, 7, 8, 9, 10, 11 + thêm bảng "Ký hiệu → nghĩa") |
| `TC-SUP-005` | UC-01, UC-04 (bước 4), XS-01 (bước 5, Blocked Q-03) | Chỉ tham chiếu theo ID → **không phải sửa** nội dung. Kiểm lại bước 4 "ghi nhận có trim NBSP không" vẫn khớp UC-01 sau sửa |
| `TC-SIN-017` | XS-01, XS-02 (bước 3, Blocked Q-03) | Không ảnh hưởng (XS-01/02 không có ký tự đặc biệt, không bị báo) |
| `TC-TYP-005` | XS-01 (cả TC Blocked Q-03) | Không ảnh hưởng |
| `04-qa/test-cases/README.md` dòng 4 | Tên file | Không đổi tên file → không sửa |
| `04-qa/test-data/realistic-dataset.md` dòng 179 | Tên file | Không đổi tên file → không sửa |
| Automation spec | Không có spec nào trong dự án dùng UC-xx | Không ảnh hưởng |
| `TC-SCOPE-001`, `TC-SUP-001/003`, `realistic-dataset.md`, `data-log.md` có chuỗi `QA-AUTO Phân phối …` | Không phải UC-03 (chuỗi NFC thường, không bị báo) | **Không sửa** — chỉ lưu ý không nhầm với UC-03 |

Ghi nhận thêm (không thuộc phạm vi sửa, để theo dõi): UC-02, UC-03, UC-05 hiện **không có TC nào tham chiếu**. Không thêm TC trong phiếu này; qa-test-designer ghi nhận vào `_traceability.md`/ghi chú nếu muốn đề xuất bổ sung ở vòng sau.

## 3. Danh sách dòng cần sửa
Cột tính theo code point (theo báo cáo công cụ). Giá trị đề xuất là **giá trị đích**; người sửa tự đối chiếu lại bằng `qa-guard`.

| Dòng | Phát hiện | Hiện trạng | Sửa thành (đề xuất) | Ý đồ phải giữ |
|---|---|---|---|---|
| 3 | B01 U+00A0 cột 91 | Hướng dẫn "viết bằng escape", ví dụ `copy(...)` chứa NBSP thật | Viết lại đoạn mở đầu: ký tự đặc biệt ghi bằng ký hiệu `{U+XXXX}` (một ký hiệu = một ký tự, không gạch chéo); khi test tay, sinh chuỗi trong DevTools Console bằng `String.fromCodePoint(...)`, ví dụ `copy('QA-AUTO-U1' + String.fromCodePoint(0x00A0))` rồi dán. Không dán ký tự thật vào tài liệu | Hướng dẫn tester tạo được chuỗi thật khi thực thi; không còn ký tự thật/gạch chéo trong file |
| 5 | (không báo, nhưng lệch quy ước) | Tiêu đề cột "Biểu thức JS (escape)" | "Giá trị (ký hiệu `{U+XXXX}`)" | Nhất quán quy ước |
| 7 | B01 U+00A0 cột 52 | UC-01: NBSP thật ở cuối `QA-AUTO-U1` | `QA-AUTO-U1{U+00A0}` — chuỗi 11 ký tự, NBSP ở cuối | NBSP **ở cuối** (test trim), không phải dấu cách thường U+0020 |
| 8 | B01 U+200B cột 75 | UC-02: ZWSP thật giữa `QA-AUTO-U` và `2` | `QA-AUTO-U{U+200B}2` | ZWSP **giữa** `U` và `2` (tên "nhìn giống" `QA-AUTO-U2`) |
| 9 | B03 (file không NFC) + B02 U+0302 cột 86, U+0302 cột 92, U+0301 cột 93 | UC-03: chuỗi NFD thật | NFC: `QA-AUTO-Phân phối` (chữ dựng sẵn, giữ nguyên). NFD: `QA-AUTO-Pha{U+0302}n pho{U+0302}{U+0301}i` kèm mô tả "chuỗi NFD (dấu tổ hợp tách rời), nhìn giống bản NFC" | **Bắt buộc giữ cặp NFC vs NFD** — không được thay bản NFD bằng chữ dựng sẵn (mất ý đồ test chuẩn hóa). Sửa luôn cột "Mục đích": hiện ghi "e + dấu sắc" là **sai** so với dữ liệu thật (a + mũ U+0302; o + mũ U+0302 + sắc U+0301) → ghi "NFD (a/o + dấu tổ hợp) so với NFC" |
| 10 | B01 U+200D cột 49, 59; B06 `u{1F468}` cột 40, `u{1F469}` cột 50, `u{1F467}` cột 60 | UC-04: escape có gạch chéo + ZWJ thật | `QA-AUTO-{U+1F468}{U+200D}{U+1F469}{U+200D}{U+1F467}` | Đúng thứ tự man–ZWJ–woman–ZWJ–girl (emoji ghép gia đình); **không** để lại gạch chéo (sai giá trị) |
| 11 | B05 U+05E9, U+05DC, U+05D5, U+05DD cột 43–46 | UC-05: 4 chữ Hebrew thật sau `QA-AUTO-` | `QA-AUTO-{U+05E9}{U+05DC}{U+05D5}{U+05DD}` (= "shalom") | Giữ đúng 4 ký tự RTL, đúng thứ tự logic |
| mới | Checklist mục 2 ý 5 yêu cầu | Chưa có | Thêm bảng "Ký hiệu → nghĩa": `{U+00A0}` NBSP; `{U+200B}` ZWSP; `{U+200D}` ZWJ; `{U+0302}` dấu mũ tổ hợp; `{U+0301}` dấu sắc tổ hợp; `{U+1F468}` man; `{U+1F469}` woman; `{U+1F467}` girl; `{U+05E9}{U+05DC}{U+05D5}{U+05DD}` Hebrew "shalom" | — |

XS-01, XS-02 (dòng 12–13): **không sửa**.

## 4. Yêu cầu bắt buộc
1. **Giữ nguyên ý nghĩa test của từng chuỗi** (vị trí ký tự, số ký tự, thứ tự, dạng NFC/NFD). Cột "Kỳ vọng chung" và ID UC-xx/XS-xx giữ nguyên.
2. Chỉ dùng ký hiệu `{U+XXXX}` (hex in hoa, 4–6 chữ số, không gạch chéo). Không dùng gạch chéo + `u` trong file (công cụ Write/Edit giải mã thành ký tự thật).
3. Sau khi sửa, đảm bảo **không còn ký tự thật nào** (kể cả dấu tổ hợp vô hình khi copy dòng NFC cũ) — xóa và gõ lại dòng 9 thay vì sửa tại chỗ.
4. Không đổi tên file, không đổi ID dữ liệu.
5. Ghi một dòng "Lịch sử sửa" cuối file: `2026-12-07 qa-test-designer — chuyển ký tự thật/escape sang ký hiệu {U+XXXX} (AIC-005), sửa mô tả UC-03; giá trị dữ liệu không đổi`.

## 5. TC có thể cần cập nhật
- **TC-SUP-005** bước 4: rà lại (không bắt buộc sửa); nếu sửa thì chỉ để làm rõ "UC-01 = `QA-AUTO-U1{U+00A0}`" — dùng ký hiệu, không dán ký tự thật.
- TC-SIN-017, TC-TYP-005: không cần sửa.
- Sau khi sửa, chạy `qa_guard.py tc` toàn dự án để chắc không TC nào khác chứa ký tự thật.

## 6. Tiêu chí xong (Definition of Done)
1. `python3 -I tools/qa-guard/qa_guard.py bytes projects/vending-machine/04-qa/test-data/unicode-strings.md` → **0 Lỗi, 0 Cảnh báo** (exit 0).
2. `python3 -I tools/qa-guard/qa_guard.py tc projects/vending-machine` → **không còn B01–B06** (các mã khác nếu có báo riêng cho qa-lead, không chặn phiếu này).
3. Ý nghĩa dữ liệu không đổi: đối chiếu từng dòng UC-01..UC-05 với bảng mục 3 (vị trí/thứ tự/số ký tự; cặp NFC–NFD của UC-03 còn nguyên).
4. Có bảng "Ký hiệu → nghĩa" và dòng "Lịch sử sửa".
5. Bàn giao lại qa-lead kèm kết quả 2 lệnh trên (Điều phối viên chạy và chuyển) → qa-lead review xác nhận và ghi kết quả vào file này (mục 7).

## 7. Kết quả review (qa-lead, 2026-12-07)
- **qa-guard bytes** (`unicode-strings.md`, do Điều phối viên chạy): **Đạt — 0 Lỗi, 0 Cảnh báo** (trước sửa: 9 Lỗi, 7 Cảnh báo). qa-lead tự quét thêm bằng Grep (NBSP, U+200B–U+200F, U+202A–U+202E, U+2066–U+2069, BOM, dấu tổ hợp U+0300–U+036F, Hebrew/Ả Rập, ký tự ngoài BMP, gạch chéo ngược): không có kết quả.
- **qa-guard tc** (`projects/vending-machine`): **Đạt — exit 0, 0 Lỗi, không còn B01–B06**. 108 Cảnh báo đều là T05 (TC cũ thiếu metadata mới theo AIC-005), có từ trước và **ngoài phạm vi phiếu này**; xử lý ở đợt riêng, không chặn phiếu.
- **Đối chiếu ý đồ dữ liệu** (Điều phối viên giải mã ký hiệu ra chuỗi thật, qa-lead đếm lại trên file):

| ID | Kết quả | Nhận xét |
|---|---|---|
| UC-01 | Đạt | `QA-AUTO-U1{U+00A0}` = 11 ký tự, NBSP ở cuối; có ghi chú phân biệt với U+0020 |
| UC-02 | Đạt | `QA-AUTO-U{U+200B}2` = 11 ký tự, ZWSP giữa `U` và `2` |
| UC-03 | Đạt | Giữ cặp NFC (17 ký tự, đúng dạng NFC) và NFD (20 ký tự, không NFC; U+0302 sau a, U+0302+U+0301 sau o, trùng vị trí dấu tổ hợp của bản cũ). Đã sửa cột Mục đích từ "e + dấu sắc" (sai) thành "a/o + dấu tổ hợp" |
| UC-04 | Đạt | 13 ký tự, man–ZWJ–woman–ZWJ–girl, không còn gạch chéo |
| UC-05 | Đạt | 12 ký tự, 4 chữ Hebrew đúng thứ tự logic |
| XS-01, XS-02 | Đạt | Chỉ bỏ dấu nháy đơn của biểu thức JS cũ (dấu nháy không thuộc giá trị); giá trị payload không đổi. TC dùng XS-01/02 vẫn `Blocked (Q-03)` |

- **Tiêu chí 4**: có bảng "Ký hiệu → nghĩa" (đủ mọi ký hiệu dùng trong file) và dòng "Lịch sử sửa" — Đạt. Tiêu đề cột và đoạn hướng dẫn đầu file đã theo quy ước `{U+XXXX}` (dùng `String.fromCodePoint`, không gạch chéo).
- **TC**: không TC nào đổi; TC-SUP-005 bước 4 vẫn khớp UC-01 (tham chiếu theo ID).
- **Kết luận: Approved.** Phiếu đóng (trạng thái: Done).
- **Review vòng 2**: **không cần qa-manager review vòng 2.** Đây là thay đổi cách ghi dữ liệu test: giá trị dữ liệu, ID, kỳ vọng, độ phủ AC, phạm vi test và trạng thái thực thi của TC đều không đổi. Sửa mô tả UC-03 chỉ là sửa cho khớp dữ liệu sẵn có, không đổi ý đồ test.
- Ghi nhận theo dõi (không chặn): UC-02, UC-03, UC-05 chưa có TC tham chiếu; 108 cảnh báo T05 cần một đợt bổ sung metadata riêng.

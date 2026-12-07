# Review Test Case — Quản lý kho (Warehouse), UAT v1.12.0.153 — Vòng 1: qa-lead
- **Ngày**: 2026-12-06 | **Reviewer**: qa-lead | **Kết luận**: **Approved (lead)** cho 67 TC P1 Ready (đã sửa trực tiếp các lỗi nêu ở mục 4) → chuyển **qa-manager review vòng 2**. P1 Blocked (8 TC) giữ nguyên trạng thái. P2/P3 chưa duyệt; riêng các bước XSS đã chuyển `Blocked (Q-03)`.
- **Đầu vào đã đọc**: `04-qa/test-plan.md`, `04-qa/test-strategy.md`, `04-qa/test-cases/README.md`, `_traceability.md`, `04-qa/test-data/realistic-dataset.md` (DS), `long-strings.md`, `unicode-strings.md`, toàn bộ 67 TC P1 Ready và các TC P2 có thao tác ghi dữ liệu, `00-exploration/*.md`, `open-questions.md` (Q-06 trả lời một phần).

## Checklist
- [x] Mỗi AC có ít nhất 1 TC positive và 1 TC negative — đạt với AC P1; chưa phủ AC-02-08, AC-03-14 (API) và US-17 (đã ghi trong README, chấp nhận cho đợt nhanh)
- [x] Có boundary / giá trị biên — avail. =, +1 (SOUT-014/015/017), Total 0/1 (SIN-009), 999999/1000000 (SIN-010), Expiry = ngày nhập (SIN-011)
- [x] Bước rõ ràng, làm lại được — sau khi sửa SOUT-007/014 (thêm "không Submit")
- [x] Dữ liệu test cụ thể — DS có đủ số lượng, hạn dùng, giờ, mô tả cho từng phiếu
- [x] Không trùng lặp — STK-007 chồng một phần với RET-001/003, SOUT-008 nhưng đúng vai trò thu số liệu ledger; chấp nhận
- [x] Ưu tiên hợp lý theo rủi ro — đối soát, vượt tồn, double-approve, tranh chấp tồn là P1
- [x] Ứng viên automation hợp lý — TC phụ thuộc Q-10 ghi "Không"
- [x] Phân quyền / bảo mật cơ bản — SCOPE-001..004 (đã bổ sung bước 5b cho SCOPE-003); XSS chuyển Blocked (Q-03)

## 1. Kiểm lại phép tính tồn kỳ vọng (trọng tâm 1)

Đã tính lại **toàn bộ** DS mục 2–5 và mọi số trong TC chuỗi. Kết quả:

| Kiểm | Phép tính | Kết quả |
|---|---|---|
| Total từng dòng nhập | IN-01 10×24+6 = 246; IN-02 3×30+12 = 102 và 2×30 = 60; IN-03 5×12 = 60; IN-04 4×24 = 96; IN-05 0+24 = 24; IN-X 10; IN-M1 2×24 = 48 | Đúng |
| CP1 | COCA 246+96 = 342; AQUA 60+24 = 84; SNACK 102+60 = 162 | Đúng |
| ST-07 | 342−60 = 282, C2 96−60 = 36 | Đúng |
| ST-08/09 (A-16 giữ chỗ) | avail C1 246−40 = 206; avail item 282−40 = 242 | Đúng |
| ST-10b | 246+36 = 282 hợp lệ, 283 chặn | Đúng |
| ST-14 / CP2 | 282+20−5 = 297; W=0: 302; Σ ledger 246+96−60+20−5 = 297 | Đúng |
| ST-16 | 297−6 = 291, C1 240; W=0: 296 | Đúng |
| ST-18 / ST-20 / ST-26 / ST-28 (SNACK) | 162−30 = 132; 132−100 = 32 (Sn-a 2); 32−5 = 27 (Sn-b 25); 27−2 = 25 (Sn-a 0) | Đúng |
| ST-22 / ST-24 (AQUA) | 84−60 = 24 (A1 0); 24−6 = 18 (A2 18) | Đúng |
| CP3 | COCA 240+36+15 = 291 (W=0: 240+36+20 = 296); AQUA 0+18 = 18; SNACK 0+25 = 25; Σ ledger SNACK 162−(30+100+5+2) = 25 | Đúng |
| M1 | 48−8 = 40 | Đúng |
| Dữ liệu cũ coca 1 (STK-008) | Σ Rem 78+102+9+0+59+13+11+1+1 = 274; nhập 371 − xuất 128 = 243; lệch 31; bỏ Write Off của RET → 256, lệch 18 | Đúng |
| Đếm README | P1 75 / P2 27 / P3 6 = 108 | Đúng |

**Lỗi tìm thấy (đã sửa):**
1. **DS 5.4 bảng "Phân tích lệch" — sai dấu Δ (nghiêm trọng, dễ dẫn tới kết luận sai về O-03)**. Với Δ = Warehouse Stock − Σ ledger: ledger có thêm dòng RT-02 **+10** thì Δ = **−10** (không phải +10); có thêm dòng OUT-02 **−40** thì Δ = **+40** (không phải −40); có cả hai thì +30 (đúng). Đã sửa thành "−10 / +40 / +30" kèm giải thích.
2. **DS 5.4 dòng Δ = +5**: ghi số của CP2 (302 vs 297) nhưng bảng dùng ở CP3. Đã bổ sung số CP3: 296 vs 291.
3. **Thiếu biến thể gộp batch (Q-10b)**: RT-01 có hạn 2026-12-13 **trùng hạn C2**. Nếu hệ thống cộng hàng trả vào batch gốc/cùng hạn, C2 sẽ là **51** (W=0: 56) và không có batch R1. Tổng không đổi nhưng số theo batch đổi. TC-SIN-021 bước 3 lại khẳng định C2 "không phụ thuộc Q-10" là sai. Đã sửa: DS ST-14, TC-SIN-021 bước 3, TC-SOUT-009 bước 3, TC-STK-003 bước 1, TC-STK-005 bước 4. C1 (246 rồi 240) vẫn pass/fail ngay.

Không có lỗi số học nào khác ở DS và các TC chuỗi.

## 2. Nguy cơ vượt ủy quyền (trọng tâm 2)

Phạm vi được phép (Q-06): tạo dữ liệu đánh dấu `QA-AUTO-` và Approve/Cancel phiếu trên merchant-demo-1/2. Không bật/tắt Inventory Support, không sửa Access Level/User, không Reset Sold Count, không sửa slot/Notification. Không làm security test (Q-03).

| TC / bước | Nguy cơ | Xử lý |
|---|---|---|
| TC-TYP-004 bước 4 (`purchase in`) | Nếu không bị chặn sẽ tạo vĩnh viễn trên M2 một type **không có tiền tố QA-AUTO** trùng tên type hệ thống (type không xóa được). Vượt điều kiện đánh dấu của Q-06 và gây nhầm cho người dùng khác | **Đã sửa**: không chạy, `Blocked (Q-06)` trừ khi chủ văn phòng đồng ý bằng văn bản |
| TC-TYP-004 bước 7 (LS-10 `m`×51) | Tương tự: không có tiền tố, không xóa được | **Đã sửa**: không chạy (bước 6 LS-02 đã phủ độ dài); LS-10 ghi "không dùng trên UAT" |
| TC-TYP-005 (cả TC), TC-SUP-005 bước 5, TC-SIN-017 bước 3 (payload XSS XS-01/02) | Lưu payload XSS vĩnh viễn (supplier/type/phiếu Completed không xóa được) trên UAT dùng chung là security test chủ động, chưa có `04-qa/security/scope.md` (Q-03 chặn) | **Đã sửa**: `Blocked (Q-03)`; README cập nhật (P2 Blocked 3) |
| TC-SOUT-007 bước 4, TC-SOUT-014 bước 1–3 | Biết trước O-12 (nút Add không bị chặn) → người chạy có thể Submit một SO vượt tồn trên **ITM-C của chuỗi** → hỏng toàn bộ số kỳ vọng | **Đã sửa**: ghi rõ "không bấm Submit, xóa dòng, rời form" |
| TC-SCOPE-003 (group) | Thiếu nhắc rõ không được bấm Save/Submit/"+ Create new type…" bằng tài khoản ngoài phạm vi | **Đã sửa**: thêm ghi chú. Bước 5b mới chỉ dán đúng URL của phiếu `QA-AUTO-`, không sửa/dò ID (đúng quy tắc API của strategy) |
| TC-SOUT-003 bước 2 (xem Users), TC-PERM-001 (mở Edit Access Level) | Chỉ đọc; rủi ro bấm Save nhầm ở Access Level dùng chung | Chấp nhận; nhắc người chạy: PERM-001 ưu tiên xem, **không bấm Save**, rời trang bằng nút Back/đóng tab |
| TC-STK-008, SOUT-026 (`coca 1`) | Dữ liệu không do QA tạo | Đúng: chỉ đọc / không Submit. Đạt |
| Operator `demo01` trên mọi SO | Withdraw Approve có thể đồng bộ sang app Operator/van của demo01 (I-11) | Rủi ro thấp (tài khoản demo). **Should**: Điều phối viên xác nhận demo01 là tài khoản test trước ST-07 |
| SIN-008..014, SOUT-002/014/027, RET-004 | Negative có thể vô tình tạo phiếu | Đều dùng ITM-X (sandbox) và có bước Cancel/ghi số. Đạt |

## 3. Đối chiếu với UI thật (trọng tâm 3)

| Điểm kiểm | Kết quả |
|---|---|
| Route `/CMS/inventory`, `/inventory/add`, `/inventory/suppliers`, `/inventory/sellout/list`, `/sellout/add`, `/CMS/machine/items` | Khớp `site-map-and-impact.md` |
| Form Stock In: Merchant (không `*`), Type `*`, Batch/Invoice No., Date `*`, Time `*`, Supplier (None), Description; Add Item có Unit Price, Carton, Unit Per Carton, Loose, Total tự tính, Expiry | Khớp (SIN-001, SIN-003..007) |
| Type list M2 có `Operator Return` và `+ Create new type…` | Khớp; RET tạo qua Stock In Add, type Operator Return (RET-001). Trường Write Off/Operator trên form RET **chưa quan sát** — RET-001 bước 1 bắt buộc chụp form; DS đã có nhánh W=0 |
| Toast `Please choose a Merchant first.`, `Please add at least 1 item to submit.` | Khớp nguyên văn (SIN-002, SIN-012) |
| Supplier: chỉ Merchant / Code `*` / Name `*`, Update có Active, không nút xóa | Khớp (SUP-001..004 viết theo UI, không theo A-26) |
| Stock History 7 cột: Date, Type, Quantity, Receipt #, Supplier, Performed By, Collected By | Khớp (STK-001, STK-006) |
| Stock Out: Required Quantity + Batch Selection có avail.; O-12 Add không bị chặn | Khớp; các TC đã xử lý O-12 |
| Danh sách Stock In hiển thị **Remaining** (O-04) | Khớp (SIN-021) |
| Merchant `pulsemode01` bị chuyển `/CMS/noperms?reason=warehouseSupport` | Khớp nguyên văn thông báo (SCOPE-004) |

Không có bước nào mâu thuẫn với UI đã khám phá. Những chỗ UI chưa quan sát (form RET, có trường Time ở Stock Out không, chi tiết phiếu SI có Received không) đều đã được viết dạng "ghi nhận".

## 4. Nhận xét chi tiết
| TC | Vấn đề | Xử lý | Mức |
|---|---|---|---|
| DS 5.4 | Sai dấu Δ ở dòng phiếu Cancelled; dòng +5 dùng số CP2 | Đã sửa | Must |
| DS ST-14, SIN-021, SOUT-009, STK-003, STK-005 | Thiếu biến thể RET gộp vào C2 (cùng hạn) | Đã sửa | Must |
| TYP-004 bước 4, 7 | Tạo type không tiền tố QA-AUTO, không xóa được | Đã sửa: không chạy | Must |
| TYP-005, SUP-005 b5, SIN-017 b3 | Payload XSS lưu vĩnh viễn, chưa có scope (Q-03) | Đã sửa: Blocked (Q-03) | Must |
| SOUT-007 b4, SOUT-014 b3 | Thiếu "không Submit" trên item chuỗi trong khi biết O-12 | Đã sửa | Must |
| SCOPE-003 | Test plan yêu cầu mở URL chi tiết phiếu `QA-AUTO-` của demo-2 bằng group; TC thiếu | Đã thêm bước 5b | Must |
| test-plan.md (qa-manager) | Kịch bản TC-RECON/`QA-AUTO-RECON-A`, module TC-SO/TC-SI/TC-GRP **không khớp** bộ TC thực tế (TC-STK/SOUT/SIN/SCOPE, item ITM-C/A/S). Ánh xạ: plan bước 1–5 → ST-01..ST-16; bước 6 (2 SO tranh cùng batch) → SOUT-027 (trên ITM-X); bước 7 → SOUT-019; bước 8 → SOUT-014/015/017; bước 9 → RET-001..003; bước 10 → STK-004/005; cặp FEFO → SOUT-010/011/012; đối chứng demo-1 → SCOPE-002 | Không sửa (tài liệu của qa-manager); đề nghị qa-manager ghi chú ánh xạ ở vòng 2 | Should |
| Strategy Entry | Yêu cầu `04-qa/test-data/data-log.md` đã tạo — chưa có; DS mục 6 đang đóng vai nhật ký số phiếu nhưng thiếu cột tài khoản/merchant/trạng thái cuối | Đề nghị qa-test-designer tạo `data-log.md` (hoặc qa-manager chấp nhận DS mục 6) **trước khối 2** | Should (điều kiện vào) |
| README thứ tự pha B2 | Chạy OUT-M1 (ST-29) ngay ở CP1 trong khi DS đặt sau CP3 | Vô hại (M1 cô lập); smoke set theo README | Ghi nhận |
| DS — phụ thuộc ngày | Sn-a (hạn 2026-12-04) và C2 (≤ 7 ngày) đúng cho 2026-12-06; nếu form không cho lùi Receipt Date hoặc chặn Expiry < hôm nay → Sn-a đổi 2026-12-07 (SIN-004 đã có nhánh), SOUT-010/011 mất ý nghĩa "lô hết hạn" nhưng **số lượng không đổi** | Chấp nhận | Ghi nhận |
| TC-PERM-005 | Admin tự duyệt phiếu của mình — chỉ ghi nhận, Chờ Q-23 | Đạt | — |

## 5. SMOKE EXECUTION SET (một phiên, 2026-12-06)

Mục tiêu: đủ để kết luận về toàn vẹn tồn kho (O-03 trên dữ liệu sạch), vượt tồn (O-12), batch hết hạn (O-13), Approve/Cancel/double-approve, tranh chấp tồn, cô lập merchant và route guard group (O-21). **30 TC** + 2 bước chuẩn bị. Thứ tự là bắt buộc; không chen thao tác khác vào ITM-C/A/S trong khi chạy chuỗi.

**Trước khi bắt đầu (entry, không tính TC)**: ghi version CMS = v1.12.0.153; đăng nhập được admin/group/merchant; Merchant List (chỉ xem, **không bấm toggle**) M1, M2 đang bật Inventory Support; xác nhận `demo01` là tài khoản test; mở DS mục 6 để ghi số phiếu.

| # | TC | Bước ST (DS mục 5) | Lưu ý khi chạy |
|---|---|---|---|
| 1 | TC-SUP-001 | ST-00a | Tạo SUP-N (M2) |
| 2 | TC-ITM-001 | ST-00b, ST-00d | Tạo ITM-C, ITM-A, ITM-S, ITM-X (M2) và ITM-C1 (M1); bước 2–4 thay cho baseline STK-001 (tồn 0, ledger rỗng) |
| P1 | *Chuẩn bị*: IN-X (TC-SOUT-025 bước 3) | ST-00b | ITM-X = **10** (sandbox cho #15, #29) |
| 3 | TC-TYP-002 | ST-00c | Tạo TY-IN |
| P2 | *Chuẩn bị*: TC-TYP-003 bước 1–2 | ST-00c | Tạo TY-OUT (dùng ở #25) |
| 4 | TC-SIN-003 | ST-01 | IN-01 → COCA 246 |
| 5 | TC-SIN-004 | ST-02 | IN-02 → SNACK 162 (2 dòng khác hạn) |
| 6 | TC-SIN-005 | ST-03 | IN-03 số tự sinh → AQUA 60 |
| 7 | TC-SIN-006 | ST-04 | IN-04 → COCA 342 |
| 8 | TC-SIN-007 | ST-05 | IN-05 type tùy biến → AQUA 84 |
| 9 | **TC-STK-002** | **CP1** | Chụp cả 3 Stock History |
| 10 | TC-SCOPE-002 | ST-05b + ST-29 | IN-M1 trùng số `QA-AUTO-INV-C001` ở M1; OUT-M1 Approve → ITM-C1 40; ITM-C (M2) giữ 342 |
| 11 | TC-SOUT-005 | ST-06 | Bước 1: **ghi thứ tự batch** trong Batch Selection (thay SOUT-012 bước 1 — FEFO) |
| 12 | TC-SOUT-006 | ST-07 | OUT-01 Approve → 282; quan sát PERM-005 (tự duyệt) |
| 13 | TC-SOUT-007 | ST-08, ST-09 | OUT-02 Pending; kiểm giữ chỗ (avail C1 206); **không Submit** form kiểm |
| 14 | TC-SOUT-008 | ST-10 | Cancel OUT-02 → 282, avail C1 về 246 |
| 15 | TC-SOUT-014 | ST-10b | ITM-C 282/283/1000 **không Submit**; phần Submit vượt tồn trên ITM-X (T = 10) |
| 16 | TC-RET-001 | ST-11, ST-12 | **Chụp form RET** (có trường Write Off không → chọn cột W=5 hay W=0) |
| 17 | TC-RET-003 | ST-13 | Cancel RT-02 |
| 18 | TC-RET-002 | ST-14 | Approve RT-01; ghi batch mới hay gộp C2 |
| 19 | **TC-STK-003** | **CP2** | |
| 20 | TC-SOUT-009 | ST-15, ST-16 | Write Off 6 từ C1 |
| 21 | TC-SOUT-016 | ST-17, ST-18 | Bước 1: khi mở Batch Selection cho **Withdraw**, ghi Sn-a (hết hạn) có chọn được / có nhãn Expired không (thay SOUT-011, Chờ Q-11) |
| 22 | TC-SOUT-010 | ST-19, ST-20 | Write Off 100 từ lô hết hạn |
| 23 | TC-SOUT-015 | ST-20b (bước 1–3); ST-27, ST-28 (bước 4–6) | Chạy bước 1–3 ngay sau #22; bước 4–6 sau #26 |
| 24 | TC-SOUT-017 | ST-21, ST-22 | Xuất đúng bằng Rem A1 |
| 25 | TC-SOUT-018 | ST-23, ST-24 | Type OUT tùy biến |
| 26 | TC-SOUT-019 | ST-25, ST-26 | Double-click Approve + tab cũ; phải chỉ trừ 1 lần |
| 27 | **TC-STK-004** | **CP3** (AQUA, SNACK) | Pass/fail ngay |
| 28 | **TC-STK-005** | **CP3** (COCA) | Chờ Q-10 cho giá trị; Stock = Σ Rem pass/fail ngay; đối chiếu bảng phân tích lệch DS 5.4 (đã sửa dấu) |
| 29 | TC-SOUT-027 | sau CP3 | 2 tab tranh chấp toàn bộ ITM-X; Approve vượt → Critical nếu thành công/tồn âm |
| 30 | TC-SCOPE-003 | sau CP3 | Group: 5 URL + bước 5b (URL chi tiết IN-01/OUT-01 chép từ phiên admin); DevTools Network bật; **không** Save/Submit |
| — | Dọn dẹp | DS mục 8 | Cancel mọi phiếu Pending `QA-AUTO-` còn lại; chốt DS mục 6 |

**Nếu còn thời gian (theo thứ tự)**: TC-STK-008 (coca 1, chỉ đọc), TC-SCOPE-004, TC-SOUT-011, TC-SOUT-020, TC-RET-004, TC-STK-006, TC-SIN-013, TC-SIN-011.
**Không chạy trong smoke**: TC-SOUT-012/013 (Chờ Q-11, quan sát đã gộp vào #11, #21), các TC P2/P3.

### 5.1 Số kỳ vọng sau từng bước ST (tra nhanh khi chạy)
`[ ]` = Rem từng batch. Ô trống = không đổi so với dòng trên.

| Sau bước | COCA (ITM-C) | AQUA (ITM-A) | SNACK (ITM-S) |
|---|---|---|---|
| ST-00 | 0 | 0 | 0 |
| ST-01 | 246 [C1 246] | | |
| ST-02 | | | 162 [Sn-a 102, Sn-b 60] |
| ST-03 | | 60 [A1 60] | |
| ST-04 | 342 [C1 246, C2 96] | | |
| ST-05 = **CP1** | 342 | 84 [A1 60, A2 24] | 162 |
| ST-06 (OUT-01 Pending) | 342 [A-16] | | |
| ST-07 | 282 [C1 246, C2 36] | | |
| ST-08/09 (OUT-02 Pending) | 282; avail C1 206, item 242 [A-16] | | |
| ST-10 (Cancel) / ST-10b | 282; avail C1 246 | | |
| ST-11..13 (RET Pending/Cancel) | 282 | | |
| ST-14 = **CP2** | 297 [Q-10] | 84 | 162 |
| ST-16 | 291 [C1 240] | | |
| ST-18 | | | 132 [Sn-a 102, Sn-b 30] |
| ST-20 / 20b | | | 32 [Sn-a 2, Sn-b 30] |
| ST-22 | | 24 [A1 0, A2 24] | |
| ST-24 | | 18 [A1 0, A2 18] | |
| ST-26 | | | 27 [Sn-a 2, Sn-b 25] |
| ST-28 = **CP3** | 291 [Q-10] | 18 | 25 [Sn-a 0, Sn-b 25] |

### 5.2 Bảng kỳ vọng tại checkpoint

**CP1 (sau ST-05)** — toàn bộ pass/fail ngay
| Item | Warehouse Stock | Batch (Rem, Exp) | Stock History (dòng mới → Σ) |
|---|---|---|---|
| ITM-C | **342** | C1 246 (2027-06-30), C2 96 (2026-12-13) | +246, +96 → 2 dòng, Σ 342 |
| ITM-A | **84** | A1 60, A2 24 (cùng 2027-05-31) | +60, +24 (type `QA-AUTO Điều chuyển nội bộ`) → 2 dòng, Σ 84 |
| ITM-S | **162** | Sn-a 102 (2026-12-04, đã hết hạn), Sn-b 60 (2027-01-31) | +102, +60 → 2 dòng, Σ 162 |
| ITM-X | 10 | X1 10 (2027-12-31) | +10 |
| ITM-C1 (M1) | 48 trước OUT-M1, **40** sau | M1-C1 | +48, −8 |

**CP2 (sau ST-14)**
| Item | Warehouse Stock | Batch | Σ ledger | Phán quyết |
|---|---|---|---|---|
| ITM-C | **297** (W=0: 302) | C1 246, C2 36, R1 15 (W=0: R1 20). Nếu RET gộp vào C2: C1 246, C2 51 (W=0: 56) | 246+96−60+20−5 = **297** (5 dòng; hoặc 4 dòng nếu RET là một dòng +15) | Pass/fail ngay: Stock = Σ Rem; C1 = 246; không có dòng hiệu lực của OUT-02/RT-02 (Chờ Q-10c). Giá trị 297 và Δ: **Chờ Q-10** |
| ITM-A | **84** | A1 60, A2 24 | 84 | Pass/fail ngay (không đổi từ CP1) |
| ITM-S | **162** | Sn-a 102, Sn-b 60 | 162 | Pass/fail ngay |

**CP3 (sau ST-28)**
| Item | Warehouse Stock | Batch | Stock History | Σ ledger | Phán quyết |
|---|---|---|---|---|---|
| ITM-A | **18** | A1 0 (ẩn hoặc 0), A2 18 | +60, +24, −60, −6 (4 dòng) | 60+24−60−6 = **18** | **Pass/fail ngay**: 18 / 18 / 18 |
| ITM-S | **25** | Sn-a 0, Sn-b 25 | +102, +60, −30, −100, −5, −2 (6 dòng; đúng **một** dòng −5) | 162−137 = **25** | **Pass/fail ngay**: 25 / 25 / 25 |
| ITM-C | **291** (W=0: 296) | C1 240, C2 36, R1 15 (W=0: R1 20; gộp: C2 51/56) | +246, +96, −60, +20, −5, −6 (6 dòng; 5 nếu RET +15) | 246+96−60+20−5−6 = **291** | Stock = Σ Rem và C1 = 240: pass/fail ngay. 291 và Δ: **Chờ Q-10** — đọc Δ theo DS 5.4: Δ +5 → Write Off RET không trừ tồn; Δ −10 / +40 / +30 → ledger có dòng phiếu Cancelled |
| ITM-C1 (M1) | **40** | M1-C1 40 | +48, −8 | 40 | Pass/fail ngay; không lẫn sang ITM-C |
| ITM-X | 10 (trước #29) | | | | Ghi T |

Bất kỳ lệch nào ở ITM-A/ITM-S, hoặc Stock ≠ Σ Rem ở bất kỳ item nào, là **bug High** độc lập Q-10 (strategy INV-1..6). Rem âm hoặc trừ 2 lần là **Critical**.

## Lịch sử
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Review vòng 1; sửa nội dung 14 file (DS, long-strings, README, SIN-017, SIN-021, SOUT-007, SOUT-009, SOUT-014, STK-003, STK-005, SUP-005, TYP-004, TYP-005, SCOPE-003); đặt 67 TC P1 `Approved (lead)`; lập smoke execution set | qa-lead |

# Bộ dữ liệu sát nghiệp vụ — kho máy bán hàng tự động (Warehouse)

- **Dự án**: vending-machine — CMS Pacific UAT `https://pacific-fsp-uat.styl.solutions/CMS/` (v1.12.0.153)
- **Người viết**: qa-test-designer — **Ngày**: 2026-12-06
- **Mục đích**: (1) chạy một "tuần vận hành kho" trên dữ liệu **sạch** (item mới, tồn ban đầu 0) để xác nhận/bác bỏ nghi vấn lệch đối soát **O-03**; (2) làm xương sống cho các TC Stock In / Stock Out / Approve-Cancel; (3) có dữ liệu `merchant-demo-1` để kiểm cô lập dữ liệu giữa merchant.
- **Ràng buộc (Q-06 trả lời một phần)**: chỉ tạo dữ liệu + Approve/Cancel trên **merchant-demo-2 (M2, chính)** và **merchant-demo-1 (M1, đối chứng)**. Không bật/tắt Inventory Support, không sửa Access Level/User, không Reset All Sold Count, không sửa slot/Notification.
- **Tài khoản**: admin trong `.secrets/uat-credentials.env` (không chép mật khẩu vào tài liệu). Operator dùng ở Stock Out: **demo01** (OP).
- **Quy ước**: mọi Description bắt đầu `QA-AUTO-`; mọi item/supplier/type mới bắt đầu `QA-AUTO`. Phiếu Completed không xóa được (Q-09) nên **đừng tạo thừa** — TC negative có thể vô tình tạo phiếu thì dùng item **ITM-X (sandbox)**, không dùng item của chuỗi.
- **Ngày giả định thực thi**: hôm nay = **2026-12-06**. Nếu chạy vào ngày khác, giữ nguyên ngày tuyệt đối trong bảng (đây là dữ liệu quá khứ); chỉ các quan hệ "đã hết hạn" (Sn-a hạn 2026-12-04) và "sắp hết hạn ≤ 7 ngày" (C2 hạn 2026-12-13) là phụ thuộc ngày hiện tại — nếu lệch ngày, ghi lại và điều chỉnh kỳ vọng nhãn Expired/Expiring soon.
- **Receipt Date lùi ngày**: Date/Time trên form Stock In được nhập tay quá khứ (A-25: quá khứ hợp lệ). Nếu form không cho lùi ngày → ghi nhận vào kết quả, dùng ngày hôm nay với đúng **thứ tự giờ** trong bảng (hạn dùng giữ nguyên; riêng lô Sn-a nhập hôm nay hạn 2026-12-04 sẽ vi phạm "Expiry > Receipt Date" → đổi Sn-a thành hạn 2026-12-07 và ghi chú, nhãn Expired của Sn-a khi đó không kiểm được).

## 1. Danh mục

### 1.1 Merchant / người dùng
| ID | Giá trị | Ghi chú |
|---|---|---|
| M2 | merchant-demo-2 | Merchant chính, đã bật Inventory Support, có supplier sẵn "coca cola", "pepsi" |
| M1 | merchant-demo-1 | Đối chứng cô lập dữ liệu; có phiếu sẵn trùng số SI-20261127-0001 với M2 (O-07) |
| OP | demo01 | Operator nhận hàng (Collected By) trên mọi SO của M2 |
| OP-M1 | (ghi lại operator đầu tiên hợp lệ trong dropdown của M1) | Dùng cho OUT-M1-01 |

### 1.2 Item (tạo ở Item Management, US-15 AC-15-01) — Description luôn `QA-AUTO-...`
| ID | Merchant | Item Name | SKU/UPC/EAN (giả lập, không phải mã thật) | Giá bán (SGD) | Quy cách | Description |
|---|---|---|---|---|---|---|
| ITM-C | M2 | `QA-AUTO Coca-Cola 320ml lon` | `899QA00000011` | 1.50 | 24 lon/thùng | `QA-AUTO-Item đối soát chính` |
| ITM-A | M2 | `QA-AUTO Aquafina 500ml` | `899QA00000028` | 1.20 | 12 chai/thùng | `QA-AUTO-Item nước đóng chai` |
| ITM-S | M2 | `QA-AUTO Snack khoai tây 52g` | `899QA00000035` | 2.00 | 30 gói/thùng | `QA-AUTO-Item hạn ngắn, dùng cho Write Off` |
| ITM-X | M2 | `QA-AUTO Kẹo dẻo 30g sandbox` | `899QA00000042` | 0.80 | gói lẻ | `QA-AUTO-Sandbox cho TC negative` |
| ITM-D | M2 | `QA-AUTO Item xóa thử` | `899QA00000059` | 1.00 | — | `QA-AUTO-Item dùng cho TC xóa (TC-ITM-005)` |
| ITM-N | M2 | `QA-AUTO Item không mô tả` | `899QA00000066` | 1.00 | — | **để trống có chủ đích** (TC-ITM-002, O-11) |
| ITM-C1 | M1 | `QA-AUTO Coca-Cola 320ml lon` (cùng tên ITM-C) | `899QA00000110` | 1.50 | 24 lon/thùng | `QA-AUTO-Item M1 đối chứng` |

Nếu ô SKU không nhận chữ (`899QA...`) → dùng `2990000000011`, `...028`, `...035`, `...042`, `...059`, `...110` (dải 299 = mã nội bộ, không trùng thương hiệu) và ghi nhận. **Không dùng mã EAN thật** của Coca-Cola/Aquafina/Snack.

### 1.3 Supplier
UI thật (`00-exploration/inventory-observations.md` mục 6): Supplier chỉ có **Merchant, Supplier Code \*, Supplier Name \*** (và toggle **Active** ở dialog Update). Không có trường liên hệ/địa chỉ, không có nút xóa.

| ID | Merchant | Supplier Code | Supplier Name | Ghi chú |
|---|---|---|---|---|
| SUP-CC | M2 | (có sẵn) | `coca cola` | Có sẵn — cấp Coca |
| SUP-PP | M2 | (có sẵn) | `pepsi` | Có sẵn — cấp Aquafina (thương hiệu PepsiCo) |
| SUP-N | M2 | `QA-AUTO-SUP-LC01` | `QA-AUTO Phân phối Lion City` | **Tạo mới** (TC-SUP-001) |
| SUP-N1 | M1 | `QA-AUTO-SUP-LC01` | `QA-AUTO Phân phối Lion City` | Cùng Code + Name với SUP-N, tạo ở M1 (TC-SUP-003) |
| SUP-T | M2 | `QA-AUTO-SUP-TMP01` | `QA-AUTO Supplier tạm` | Chỉ dùng cho TC-SUP-006 (sửa/Active) |
| (M1 có sẵn) | M1 | — | `coca`, `aquafina` | Dùng đối chiếu cô lập |

### 1.4 Stock In/Out type tùy biến (tạo bằng "+ Create new type…")
| ID | Merchant | Chiều | Tên |
|---|---|---|---|
| TY-IN | M2 | IN | `QA-AUTO Điều chuyển nội bộ` |
| TY-OUT | M2 | OUT | `QA-AUTO Điều chuyển nội bộ` (cùng tên, khác chiều — A-20 cho phép; nếu hệ thống báo trùng thì dùng `QA-AUTO Điều chuyển nội bộ OUT` và ghi nhận) |

## 2. Phiếu nhập (Stock In)

Cột "Total" = Carton × Unit Per Carton + Loose. Tên batch (nhãn nội bộ) dùng trong các bảng tồn.

| ID | Merchant | Type | Receipt Date / Time | Supplier | Batch/Invoice No. | Description | Dòng item: Unit Price (SGD), Carton, Unit/Carton, Loose → Total, Expiry | Nhãn batch |
|---|---|---|---|---|---|---|---|---|
| IN-01 | M2 | Purchase In | 2026-11-30 08:30 | SUP-CC `coca cola` | `QA-AUTO-INV-C001` (nhập tay) | `QA-AUTO-Nhập Coca lô 1 theo thùng` | ITM-C: 0.85, 10, 24, 6 → **246**, Exp 2027-06-30 (hạn xa) | **C1** |
| IN-02 | M2 | Purchase In | 2026-11-30 10:00 | SUP-N | `QA-AUTO-INV-L001` | `QA-AUTO-Nhập snack 2 hạn khác nhau` | Dòng 1 ITM-S: 1.10, 3, 30, 12 → **102**, Exp 2026-12-04 (đã hết hạn tại 12-06). Dòng 2 ITM-S: 1.10, 2, 30, 0 → **60**, Exp 2027-01-31 | **Sn-a** (102), **Sn-b** (60) — cùng Batch No., khác Exp |
| IN-03 | M2 | Purchase In | 2026-12-01 09:00 | SUP-PP `pepsi` | **để trống** (tự sinh) | `QA-AUTO-Nhập Aquafina 5 thùng` | ITM-A: 0.55, 5, 12, 0 → **60**, Exp 2027-05-31 | **A1** |
| IN-04 | M2 | Purchase In | 2026-12-03 14:00 | SUP-CC | `QA-AUTO-INV-C002` | `QA-AUTO-Nhập Coca lô 2 hạn gần` | ITM-C: 0.88, 4, 24, 0 → **96**, Exp 2026-12-13 (≤ 7 ngày, hạn **gần hơn** C1, nhập **sau** C1) | **C2** |
| IN-05 | M2 | TY-IN `QA-AUTO Điều chuyển nội bộ` | 2026-12-04 09:30 | None | để trống | `QA-AUTO-Nhận điều chuyển từ kho phụ` | ITM-A: 0.55, 0, (trống), 24 → **24**, Exp 2027-05-31 (cùng hạn A1, nhập sau → hòa hạn) | **A2** |
| IN-X | M2 | Purchase In | 2026-12-05 08:00 | None | `QA-AUTO-INV-X001` | `QA-AUTO-Sandbox tồn ban đầu` | ITM-X: 0.20, 0, (trống), 10 → **10**, Exp 2027-12-31 | **X1** |
| IN-M1 | M1 | Purchase In | 2026-12-01 09:00 | SUP-N1 | `QA-AUTO-INV-C001` (**trùng số với IN-01 ở M2**, O-07) | `QA-AUTO-M1 nhập Coca đối chứng` | ITM-C1: 0.90, 2, 24, 0 → **48**, Exp 2027-03-31 | **M1-C1** |

## 3. Phiếu trả hàng (Operator Return) — type `Operator Return`, Pending khi tạo

| ID | Merchant | Receipt Date / Time | Description | Dòng item | Hành động |
|---|---|---|---|---|---|
| RT-01 | M2 | 2026-12-05 16:00 | `QA-AUTO-demo01 trả hàng từ máy, 5 lon móp` | ITM-C: Carton 0, Loose **20** (R = 20), **Write Off W = 5** (nếu form có trường này), Exp 2026-12-13, Operator/Collected = demo01 (nếu có trường) | **Approve** |
| RT-02 | M2 | 2026-12-05 16:30 | `QA-AUTO-Phiếu trả hàng nhập nhầm, hủy` | ITM-C: Loose **10**, W = 0, Exp 2026-12-13 | **Cancel** |

> Form RET chưa được quan sát (trường Write Off, Operator). Bước tạo RT-01 phải **ghi lại đúng các trường thực tế** của form. Nếu **không có** trường Write Off: đặt W = 0, mọi số kỳ vọng COCA từ ST-14 tăng thêm **+5** (xem cột "nếu W=0").

## 4. Phiếu xuất (Stock Out) — tất cả Date = 2026-12-06, Operator = demo01 (M2)

| ID | Type | Item | Số lượng & batch (chọn **tay** để số kỳ vọng không phụ thuộc Q-11) | Description | Hành động |
|---|---|---|---|---|---|
| OUT-01 | Withdraw | ITM-C | **60** từ C2 | `QA-AUTO-Châm máy VM-A` | Approve |
| OUT-02 | Withdraw | ITM-C | **40** từ C1 | `QA-AUTO-Phiếu xuất tạo nhầm số lượng` | **Cancel** |
| OUT-03 | Write Off | ITM-C | **6** từ C1 | `QA-AUTO-Hỏng do móp thùng khi vận chuyển` | Approve |
| OUT-04 | Withdraw | ITM-S | **30** từ Sn-b | `QA-AUTO-Châm máy VM-B` | Approve |
| OUT-05 | Write Off | ITM-S | **100** từ Sn-a (batch đã hết hạn) | `QA-AUTO-Hủy snack hết hạn 2026-12-04` | Approve |
| OUT-06 | Withdraw | ITM-A | **60** từ A1 (đúng bằng Rem của A1) | `QA-AUTO-Châm máy VM-C` | Approve |
| OUT-07 | TY-OUT `QA-AUTO Điều chuyển nội bộ` | ITM-A | **6** từ A2 | `QA-AUTO-Chuyển sang kho phụ` | Approve |
| OUT-08 | Withdraw | ITM-S | **5** từ Sn-b | `QA-AUTO-Phiếu để thử bấm Approve 2 lần` | Approve (double-click) |
| OUT-09 | Write Off | ITM-S | **2** từ Sn-a (đúng bằng Rem còn lại) | `QA-AUTO-Hủy nốt 2 gói hết hạn` | Approve |
| OUT-M1 | Withdraw | ITM-C1 (M1) | **8** từ M1-C1, Operator = OP-M1 | `QA-AUTO-M1 châm máy đối chứng` | Approve |

## 5. Chuỗi thực thi & bảng tồn kỳ vọng sau MỖI bước

Cột kỳ vọng ghi **Warehouse Stock tổng** và **Remaining từng batch**. "Ledger" = dòng **mới** trong Stock History của item (Quantity có dấu theo A-25; dấu/hiển thị thật ghi lại). Giá trị chịu ảnh hưởng Q-10 đánh dấu **[Q-10]**; giả định A-16 (SO/RET Pending không đổi tồn, Cancel không đổi tồn) đánh dấu **[A-16]**.

### 5.1 Chuẩn bị (ST-00) — tồn mọi item = 0
| Bước | Việc | Kỳ vọng |
|---|---|---|
| ST-00a | Tạo SUP-N (M2) — TC-SUP-001 | Supplier xuất hiện, Active |
| ST-00b | Tạo ITM-C, ITM-A, ITM-S, ITM-X (M2) — TC-ITM-001; kiểm TC-SOUT-025 trên ITM-X (avail 0) | Warehouse Stock mỗi item = **0**, Stock History rỗng |
| ST-00c | Tạo TY-IN, TY-OUT (M2) — TC-TYP-002/003 | Type có trong dropdown đúng chiều |
| ST-00d | M1: tạo SUP-N1 (TC-SUP-003), ITM-C1 | ITM-C1 tồn 0 |

### 5.2 Nhập hàng
| Bước | Việc | COCA (ITM-C) | AQUA (ITM-A) | SNACK (ITM-S) | Ledger mới |
|---|---|---|---|---|---|
| ST-01 | IN-01 (TC-SIN-003) | **246** [C1 246] | 0 | 0 | ITM-C: Purchase In **+246**, Supplier `coca cola`, Receipt # `QA-AUTO-INV-C001` |
| ST-02 | IN-02 (TC-SIN-004) | 246 | 0 | **162** [Sn-a 102 (Exp 2026-12-04), Sn-b 60 (Exp 2027-01-31)] | ITM-S: Purchase In **+102**, **+60**, Supplier `QA-AUTO Phân phối Lion City` |
| ST-03 | IN-03 (TC-SIN-005) | 246 | **60** [A1 60] | 162 | ITM-A: Purchase In **+60**, Supplier `pepsi`, Receipt # `SI-yyyyMMdd-nnnn` (ghi lại số thật) |
| ST-04 | IN-04 (TC-SIN-006) | **342** [C1 246, C2 96] | 60 | 162 | ITM-C: Purchase In **+96** |
| ST-05 | IN-05 (TC-SIN-007) | 342 | **84** [A1 60, A2 24] | 162 | ITM-A: `QA-AUTO Điều chuyển nội bộ` **+24**, Supplier trống |
| **CP1** | **Checkpoint 1** (TC-STK-002) | **342** | **84** | **162** | Ledger: COCA 2 dòng, AQUA 2 dòng, SNACK 2 dòng |
| ST-05b | IN-M1 trên M1 (TC-SCOPE-002) | — | — | — | M1: ITM-C1 tồn **48** [M1-C1 48] |

### 5.3 Xuất / Trả / Hủy
| Bước | Việc | COCA | AQUA | SNACK | Ledger mới / ghi chú |
|---|---|---|---|---|---|
| ST-06 | Tạo OUT-01 (Withdraw 60 từ C2) → Pending (TC-SOUT-005) | **342** không đổi **[A-16]** | 84 | 162 | Chưa có dòng ledger **[A-16]** |
| ST-07 | Approve OUT-01 (TC-SOUT-006) | **282** [C1 246, C2 **36**] | 84 | 162 | ITM-C: Withdraw **−60**, Collected By = demo01 |
| ST-08 | Tạo OUT-02 (Withdraw 40 từ C1) → Pending (TC-SOUT-007) | 282 không đổi | 84 | 162 | Chưa có dòng. Avail C1 khi lập phiếu mới = 246 − 40 = **206**; avail item = **242** **[A-16]** |
| ST-09 | (kiểm, không Submit) mở Add Item của Stock Out mới, chọn ITM-C | 282 | — | — | Batch Selection: C1 avail **206**, C2 avail **36** **[A-16]** |
| ST-10 | **Cancel** OUT-02 (TC-SOUT-008) | **282** [C1 246, C2 36] | 84 | 162 | Không dòng ledger hiệu lực **[Q-10c]**; avail C1 trở lại **246** |
| ST-10b | (kiểm tra vượt tồn, không tạo phiếu) TC-SOUT-014: Required 282 hợp lệ, **283** bị chặn | 282 | | | Không phiếu nào được tạo |
| ST-11 | Tạo RT-01 (Operator Return R 20, W 5) → Pending (TC-RET-001) | 282 | 84 | 162 | Chưa có dòng **[A-16, Q-10c]** |
| ST-12 | Tạo RT-02 (R 10) → Pending | 282 | | | Chưa có dòng |
| ST-13 | **Cancel** RT-02 (TC-RET-003) | 282 | | | Không đổi tồn |
| ST-14 | **Approve** RT-01 (TC-RET-002) | **297** [C1 246, C2 36, R1 15] **[Q-10]**; nếu W=0: **302** [R1 20]. RT-01 cùng hạn 2026-12-13 với C2 → nếu hệ thống gộp vào C2 (Q-10b): C2 **51** (W=0: 56), không có R1 — tổng không đổi | 84 | 162 | Ledger **[Q-10]**: Operator Return **+20** và Write Off **−5** (hoặc 1 dòng +15) |
| **CP2** | **Checkpoint 2** (TC-STK-003) — mọi thứ trước Write Off | 297 (302) | 84 | 162 | Σ ledger COCA = 246+96−60+15 = **297** |
| ST-15 | Tạo OUT-03 (Write Off 6 từ C1) → Pending (TC-SOUT-009) | 297 | | | Chưa có dòng |
| ST-16 | Approve OUT-03 | **291** [C1 **240**, C2 36, R1 15]; nếu W=0: **296** [R1 20] | | | ITM-C: Write Off **−6** |
| ST-17 | Tạo OUT-04 (Withdraw 30 từ Sn-b) (TC-SOUT-016) | | | 162 | |
| ST-18 | Approve OUT-04 | 291 | 84 | **132** [Sn-a 102, Sn-b **30**] | ITM-S: Withdraw **−30**, Collected By demo01 |
| ST-19 | Tạo OUT-05 (Write Off 100 từ Sn-a hết hạn) (TC-SOUT-010) | | | 132 | |
| ST-20 | Approve OUT-05 | 291 | 84 | **32** [Sn-a **2**, Sn-b 30] | ITM-S: Write Off **−100** |
| ST-20b | (kiểm, TC-SOUT-015) Write Off từ Sn-a: 3 bị chặn (avail 2), 2 hợp lệ nhưng chưa Submit | 291 | 84 | 32 | Không phiếu mới |
| ST-21 | Tạo OUT-06 (Withdraw 60 từ A1 = toàn bộ Rem) (TC-SOUT-017) | | 84 | | |
| ST-22 | Approve OUT-06 | 291 | **24** [A1 **0**, A2 24] | 32 | ITM-A: Withdraw **−60**; A1 Rem 0 (ẩn hoặc hiện 0) |
| ST-23 | Tạo OUT-07 (TY-OUT 6 từ A2) (TC-SOUT-018) | | 24 | | |
| ST-24 | Approve OUT-07 | 291 | **18** [A1 0, A2 **18**] | 32 | ITM-A: `QA-AUTO Điều chuyển nội bộ` **−6** |
| ST-25 | Tạo OUT-08 (Withdraw 5 từ Sn-b) (TC-SOUT-019) | | | 32 | |
| ST-26 | Bấm **Approve 2 lần liên tiếp** OUT-08 | 291 | 18 | **27** [Sn-a 2, Sn-b **25**] | Chỉ **1** dòng Withdraw **−5**, không −10 |
| ST-27 | Tạo OUT-09 (Write Off 2 từ Sn-a) | | | 27 | |
| ST-28 | Approve OUT-09 | 291 | 18 | **25** [Sn-a **0**, Sn-b 25] | ITM-S: Write Off **−2** |
| **CP3 (FINAL)** | **Đối soát cuối** (TC-STK-004/005) | **291** [C1 240, C2 36, R1 15]; (W=0: **296**, R1 20) | **18** [A1 0, A2 18] | **25** [Sn-a 0, Sn-b 25] | Xem 5.4 |
| ST-29 | OUT-M1 trên M1 (TC-SCOPE-002) | — | — | — | M1: ITM-C1 = **40** [M1-C1 40] |

### 5.4 Ledger kỳ vọng cuối (Stock History) và công thức đối soát
| Item | Dòng Stock History kỳ vọng (cũ → mới) | Σ ledger | Warehouse Stock | Σ Rem batch |
|---|---|---|---|---|
| ITM-A (AQUA, **không có RET**) | Purchase In +60; `QA-AUTO Điều chuyển nội bộ` +24; Withdraw −60; `QA-AUTO Điều chuyển nội bộ` −6 → **4 dòng** | 60+24−60−6 = **18** | **18** | 0+18 = **18** |
| ITM-S (SNACK, **không có RET**) | Purchase In +102; Purchase In +60; Withdraw −30; Write Off −100; Withdraw −5; Write Off −2 → **6 dòng** | 162−137 = **25** | **25** | 0+25 = **25** |
| ITM-C (COCA, **có RET**) **[Q-10]** | Purchase In +246; Purchase In +96; Withdraw −60; Operator Return +20 và Write Off −5 (hoặc +15); Write Off −6 → **5–6 dòng** | 246+96−60+15−6 = **291** | **291** | 240+36+15 = **291** |
| ITM-C1 (M1) | Purchase In +48; Withdraw −8 → 2 dòng | **40** | **40** | **40** |

**Phân tích lệch (để kết luận O-03 trên dữ liệu sạch)** — thực hiện ở TC-STK-005. Đặt Δ = Warehouse Stock − Σ ledger của ITM-C:
| Δ quan sát | Giải thích có thể | Kết luận |
|---|---|---|
| 0 và ITM-A, ITM-S cũng 0 | Công thức nhất quán trên dữ liệu sạch | O-03 **không tái hiện**; lệch ở coca 1 do dữ liệu lịch sử/thao tác cũ — ghi nhận, vẫn báo chủ văn phòng |
| ITM-A, ITM-S = 0; ITM-C Δ = **+5** (CP2: Stock 302 vs ledger 297; CP3: Stock 296 vs ledger 291) | Write Off đi kèm RET **không trừ** Remaining | Bug High (nếu Q-10 xác nhận W ⊂ R) |
| ITM-A, ITM-S = 0; ITM-C Δ = **−10** (ledger có RT-02 +10) hoặc **+40** (ledger có OUT-02 −40) hoặc **+30** (có cả hai) | Ledger có dòng của phiếu Cancelled (RT-02 +10, OUT-02 −40). Δ = Stock − Σ ledger nên dòng +10 thừa cho Δ âm, dòng −40 thừa cho Δ dương | Bug High (nếu Q-10c: Cancelled không được ghi) |
| ITM-A hoặc ITM-S ≠ 0 | Lỗi trừ batch/ghi ledger ở **Stock Out** (không liên quan RET) | Bug High — dừng, ghi danh sách phiếu |
| Δ khác các giá trị trên | Ghi toàn bộ số liệu từng dòng ledger và từng batch | Bug High, báo BA |

## 6. Nhật ký số phiếu thực tế (Điều phối viên điền khi chạy)
| ID | Số phiếu thực tế | Thời điểm tạo thực (giờ máy) | Receipt Date/Time hiển thị ở danh sách | Receipt Date/Time hiển thị ở Stock History | Ghi chú (ví dụ yyyyMMdd trong số phiếu = ngày tạo hay Receipt Date?) |
|---|---|---|---|---|---|
| IN-01 | `QA-AUTO-INV-C001` | | | | |
| IN-02 | `QA-AUTO-INV-L001` | | | | |
| IN-03 | | | | | (tự sinh) |
| IN-04 | `QA-AUTO-INV-C002` | | | | |
| IN-05 | | | | | (tự sinh) |
| IN-X | `QA-AUTO-INV-X001` | | | | |
| IN-M1 | `QA-AUTO-INV-C001` | | | | |
| RT-01 | | | | | |
| RT-02 | | | | | |
| OUT-01..OUT-09, OUT-M1 | | | | | |

## 7. Dữ liệu dùng chung khác
- Chuỗi dài/biên: `04-qa/test-data/long-strings.md`
- Chuỗi Unicode đặc biệt, XSS: `04-qa/test-data/unicode-strings.md`
- File upload sai định dạng (Inventory Image): `04-qa/test-data/files/invalid-image.txt` (ảnh hợp lệ: dùng một file PNG ≤ 200 KB bất kỳ trên máy thực thi)
- Dữ liệu có sẵn dùng đọc-chỉ: item `coca 1` / M2 (Warehouse Stock 274; Stock History 23 dòng; ledger nhập 371 − xuất 128 = 243 — O-03).

## 8. Dọn dữ liệu (A-09)
Cancel mọi phiếu Pending còn lại; giữ phiếu Completed có `QA-AUTO-`; ITM-D bị xóa trong TC-ITM-005; còn lại liệt kê trong bảng mục 6 để STYL dọn nếu cần.

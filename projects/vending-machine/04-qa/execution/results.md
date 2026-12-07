# Kết quả thực thi (2026-12-06, admin, CMS v1.12.0.153)
| TC | Kết quả | Ghi chú |
|---|---|---|
| TC-SUP-001 | PASS | Add Supplier: 3 trường (Merchant, Code*, Name*), toast "Supplier added.", Active, giữ dấu tiếng Việt |
| TC-ITM-001 | PASS (bước 1–5) | 5 item tạo được; SKU dạng `899QA...` được nhận; Warehouse Stock = 0; trùng tên giữa 2 merchant được phép. **Quan sát**: toggle Active mặc định **tắt** ở Add Item (phải bật tay); Currency tự điền SGD. Bước 4 (Stock History rỗng) và 6 (dropdown Stock In) kiểm tiếp ở Stock In |
| TC-SIN-003 (ST-01) | PASS | Số liệu khớp: 246, 1 dòng ledger. Total tự tính đúng. Nhập lùi ngày được |
| Quan sát O-06 (xác nhận) | Nghi bug thấp | Danh sách Stock In hiện **Receipt Date** (2026-11-30 08:30); Stock History hiện **giờ tạo thật** (2026-Dec-06 12:16:23). Hai màn hình hai mốc thời gian cho cùng một phiếu |
| TC-SIN-004 (ST-02) | PASS (có lệch thao tác) | Snack 162 [Sn-a 102 / Sn-b 60]. **IN-02 phải tách 2 phiếu**: một item không thêm được lần 2 vào cùng phiếu (item biến khỏi dropdown) → không nhập được 2 lô khác hạn của cùng item trong 1 phiếu |
| TC-SIN-005 (ST-03) | PASS | Số tự sinh `SI-20261206-0001`; Aquafina 60 |
| TC-SIN-006 (ST-04) | PASS | Coca 342 [C1 246 / C2 96] |
| TC-TYP-002 | PASS | Tạo type: dialog 1 trường "Type Name *"; type tự được chọn vào phiếu |
| TC-SIN-007 (ST-05) | PASS | Aquafina 84; type tùy biến, không supplier, số tự sinh |
| **TC-STK-002 (CP1)** | **PASS** | Coca 342, Aquafina 84, Snack 162; Stock History mỗi item 2 dòng, Σ khớp. Cột Warehouse Stock liệt kê batch Rem + Exp |
| Quan sát | Thấp | Số tự sinh `SI-yyyyMMdd-nnnn` lấy ngày **tạo** (20261206) chứ không phải Receipt Date (12-01, 12-04) |
| Quan sát | Thấp | Dropdown item ở Add Item không lọc theo chữ gõ (luôn liệt kê toàn bộ item còn lại của merchant) |
| TC-SIN-(IN-X, IN-M1) | PASS | ITM-X = 10; M1 ITM-C1 = 48. Trùng số phiếu `QA-AUTO-INV-C001` giữa M1 và M2 được chấp nhận (O-07) |
| TC-SOUT-005 (ST-06) | PASS | Tạo phiếu Withdraw 60 từ C2 → `SO-20261206-0001` Pending; tồn Coca vẫn 342 (A-16 đúng). Batch Selection xếp lô **hạn gần (C2) trước** lô hạn xa (C1). UI tự quy đổi 60 = 2 thùng + 12 lẻ, hiện "60 / 60 pcs issued" |
| TC-SOUT-006 (ST-07) | PASS | Approve mở trang `/sellout/approve/{id}` (cho sửa/xóa dòng trước khi duyệt) → toast "Stock Out approved successfully."; Coca 282, C2 Rem 36 |
| Quan sát mới | Trung bình | **Form Stock Out Add có dòng nháp lạ** (`coca 1` 22 pcs, `coca 2` 10 pcs chưa phân batch) xuất hiện sẵn dù QA không thêm; Submit bị chặn thầm (không toast lỗi, ở nguyên trang) khi còn dòng chưa phân batch |
| Quan sát mới | Thấp | Add Stock Out: Description là textarea; xóa dòng cần xác nhận "Remove Product" |
| TC-SOUT-007 (ST-08/09) | **FAIL so với giả định A-16** | OUT-02 Pending (40 từ C1) **không giữ chỗ**: form xuất mới vẫn hiện avail. 282, C1 246. → hai phiếu Pending có thể cùng lấy một lượng hàng. Chờ Q-16; kiểm hậu quả ở TC-SOUT-027 |
| TC-SOUT-008 (ST-10) | PASS | Cancel (confirm "Are you sure…") → "Stock-out cancelled successfully."; tồn Coca 282; không dòng ledger |
| TC-RET-001 (ST-11/12) | PASS | Form Operator Return **khác Purchase In**: chỉ Merchant, Type, **Operator \***, item (Carton*, Unit Per Carton*, Loose, Expiry, Unit Price); **không có Date/Time/số phiếu/Supplier/Description/Write Off**. Số `RET-yyyyMMdd-nnnn` tự sinh; hạn dùng nhập vào hiện "N/A" (không lưu). Toast "Return filed successfully — pending approval." |
| TC-RET-003 (ST-13) | PASS | Cancel RET → "Return cancelled successfully."; Cancelled |
| TC-RET-002 (ST-14) | PASS (W=0) | Trang `/sellin/return-approve/{id}`: mỗi dòng chọn **Return to Stock** hoặc **Write Off** (hộp thoại nhập số lượng trả, đếm "remaining"; có thể chia một dòng thành trả kho + Write Off). Chọn Return to Stock 20 → Confirm → Coca **302** [R1 20, hạn "—"]. Ledger: `Operator Return +20` (1 dòng) |
| **TC-STK-003 (CP2)** | **PASS** | Coca 302 = Σ ledger (246+96−60+20); Stock = Σ Rem batch; Cancelled (OUT-02, RT-02) **không** có dòng ledger (INV-7/8) |
| Quan sát (bug) | **Trung bình** | Stock History cột **Collected By** hiện người tạo phiếu (`account test auto 01`), còn danh sách Stock Out ghi Collected By = `demo01` (Operator đã chọn). Dữ liệu cũ (SO-20261204-0003 …) cũng lệch tương tự |
| Quan sát | Thấp | Hàng trả về mất hạn dùng (batch RET hiện "Exp: —") → mất truy vết hạn của lô gốc |
| TC-RET-004 (mở rộng, sandbox ITM-X) | PASS chức năng / **BUG hiển thị** | Return 10 = Return to Stock 6 + Write Off 4 trong cùng phiếu: Warehouse Stock **16 = 10+6** (đúng: phần Write Off không vào kho). Stock History: `Purchase In 10`, `Operator Return 6`, `Write Off 4` — **không có cột dấu/chiều**, và Write Off của phiếu trả (không đổi tồn) **trùng tên** với Write Off của phiếu xuất (trừ tồn). Cộng trừ sổ theo tên loại ra 12 ≠ 16 (lệch 4) |
| **KẾT LUẬN SƠ BỘ O-03** | Medium–High (UX/đối soát) | Trên dữ liệu sạch: **Stock = Σ Rem batch luôn đúng**; không tái hiện lỗi trừ/cộng sai tồn. Phần lệch ở `coca 1` (274 vs 243) **một phần** giải thích được bằng các Write Off trong phiếu RET (4+9=13 → 256); **còn lệch 18 chưa giải thích được** (dữ liệu lịch sử). Rủi ro nghiệp vụ: người dùng không thể đối soát bằng mắt từ Stock History (thiếu chiều ±, 2 nghĩa của "Write Off"). Đề xuất: thêm cột chiều/ghi chú "(không ảnh hưởng tồn)" hoặc đổi tên loại. Chờ Q-10 |
| TC-SOUT-009 (ST-15/16) | PASS | Write Off 6 từ C1 → Coca 296. Form Write Off **không có "Required Quantity"**: chọn batch rồi nhập Carton/Loose ("N pcs to write off") |
| TC-SOUT-016 (ST-17/18) | PASS | Withdraw 30 từ Sn-b → Snack 132 |
| TC-SOUT-016 bước 1 / O-13 | **FAIL (nghi High)** | Khi Withdraw, lô **đã hết hạn** (Sn-a Exp 2026-12-04, hôm nay 12-06) được xếp **đầu danh sách, tự gán** vào phiếu, **không có nhãn/cảnh báo hết hạn**, và 2 gói hết hạn tính trong "32 avail." → hàng hết hạn có thể bị xuất đi châm máy. Chờ Q-11 (proposal có chặn hay không); nếu có → High (an toàn thực phẩm) |
| TC-SOUT-010 (ST-19/20) | PASS | Write Off 100 từ lô hết hạn → Snack 32 [Sn-a 2, Sn-b 30]; batch Rem 0 bị ẩn khỏi danh sách chọn |
| TC-SOUT-015 / O-12 | PASS (hạ mức) | Nhập Required 33 (>32), 1000, −1, 0, 2.5: ô nhập **không báo lỗi, nút Add không khoá**. Nhưng bấm Add: chặn "Each batch row must have a quantity greater than 0" (chưa phân batch) và **"Batch QA-AUTO-INV-L001 only has 2 pcs available — reduce the quantity or pick a different batch."** khi phân bổ vượt lô → không xuất vượt tồn được. Chỉ thiếu validation tại ô (UX, Low) |
| TC-SOUT-017 (ST-21/22) | PASS | Withdraw 60 = toàn bộ Rem A1 → Aquafina 24; lô A1 biến khỏi danh sách |
| TC-SOUT-018 (ST-23/24) | PASS | Type OUT tùy biến (tạo trong form, trùng tên type IN: cho phép) → Aquafina 18 |
| TC-SOUT-019 (ST-25/26) | **PASS** | Bấm Approve **3 lần** (cách 40 ms/60 ms): 1 toast "Stock Out approved successfully.", chỉ **1** dòng Withdraw −5 → Sn-b 25 (không −10/−15) |
| TC-SOUT-015 bước 4–6 / ST-27/28 | PASS | Write Off 2 gói cuối Sn-a → Sn-a 0 |
| **TC-STK-004 (CP3 AQUA, SNACK)** | **PASS** | Aquafina **18** (4 dòng ledger, Σ = 60+24−60−6 = 18); Snack **25** (6 dòng, Σ = 162−137 = 25) |
| **TC-STK-005 (CP3 COCA)** | **PASS (W=0)** | Coca **296** [C1 240, C2 36, R1 20]; 5 dòng ledger; Σ = 246+96−60+20−6 = 296 = Stock = Σ Rem. Mọi item: **Warehouse Stock = Σ Rem batch = Σ ledger có dấu** (nếu coi Write Off của phiếu trả là thông tin). **O-03 không tái hiện trên dữ liệu sạch** |
| Quan sát | Thấp | Form Stock Out Add luôn mở với 2 dòng nháp lạ `coca 1`/`coca 2` (chưa phân batch) — phải xóa tay trước khi Submit; Submit bị chặn không toast lỗi rõ |
| TC-SOUT-027 (sandbox ITM-X) | **PASS** | 2 phiếu Withdraw 10 cùng lấy lô X1 (còn đúng 10) đều **tạo được** (Pending không giữ chỗ). Duyệt #1: thành công (ITM-X 16→6). Duyệt #2: bị từ chối "Insufficient available stock in the selected batch (possible concurrent depletion)." → **không âm tồn**. Hạn chế: lỗi chỉ lộ ở bước duyệt |
| TC-SCOPE-003 (group `grouptest`, group 19) | PASS (lưu ý) | Mở trực tiếp `/sellin/detail/3307` và `/sellout/edit/3326` (phiếu `QA-AUTO` của merchant-demo-2): **trang mở được, không bị chặn**, nội dung rỗng; API `/w/warehouse/receipt/3307/detail`, `/w/warehouse/sellout/3326` trả **HTTP 200** nhưng thân là lỗi `FSP-ErrorCode 2002 "An unknown error has occurred"` → **không lộ dữ liệu**. Vấn đề: không có route guard/noperms (khác merchant bị chặn đúng), màn "Edit" hiện nút **Update**, lỗi API trả 200 + thông báo chung chung. O-21 hạ từ High xuống **Medium** |
| Quan sát | Thấp–TB | Nút "visibility" (xem) của phiếu xuất dẫn tới route `/sellout/edit/{id}` — xem phiếu đã Completed bằng màn Edit |
| Dọn dẹp | Xong | Không còn phiếu Pending do QA tạo (RET-0002, SO-0002, SO-0011 = Cancelled; còn lại Completed). Dữ liệu `QA-AUTO` Completed không xóa được (Q-09) |

## Đợt chạy 2026-12-06 (chiều) — tài khoản group/merchant, merchant Pulse VM v16 (id 381)

| Mục | Kết quả | Ghi chú |
|---|---|---|
| Q-21 Inventory Support là điều kiện | PASS | Dropdown Merchant ở Stock In/Out chỉ có merchant bật kho (3/382 khi chưa bật 381; thêm Pulse VM v16 sau khi bật) |
| Group tự bật Inventory Support cho merchant của group | PASS | Toast "Update inventory support status success"; có hộp thoại xác nhận Apply |
| Group tạo Supplier / Stock In (Purchase In) | PASS | QA-AUTO-P-INV001: 5×20+7 = 107, Exp 2027-06-30, Completed |
| Group tạo Stock Out Withdraw (type tự tạo) → Pending → Approve | PASS | SO-20261206-0001 (100) Completed; số phiếu đếm theo merchant (bắt đầu 0001) |
| Pending giữ chỗ (Q-16) | **FAIL (BUG-001)** | Form vẫn hiện "107 avail." khi đã có Pending 100; SO-0002 (50) tạo được; duyệt SO-0002 bị từ chối "Insufficient available stock…"; Cancel thành công |
| Tự duyệt phiếu do mình tạo (Q-23, có quyền) | PASS | Group tạo và Approve SO-0001 |
| Phạm vi dữ liệu — merchant (Q-22) | PASS | `pulsemode01` chỉ thấy phiếu của Pulse VM v16 (không thấy dữ liệu merchant-demo-1/2); mở chi tiết phiếu merchant khác → "Failed to load receipt detail" (API 200 + 2002) |
| Phạm vi dữ liệu — group (Q-22) | PASS | `grouptest` chỉ thấy 1 merchant (Pulse VM v16) và 2 máy (1121, 1352) |
| Tắt Inventory Support khi còn tồn (Q-17) | Quan sát | Không cảnh báo tồn 7 pcs; danh sách Stock Out hiện trống; (BUG-018) |
| Hoàn nguyên cài đặt | Xong | Inventory Support của merchant 381 đã TẮT lại (xem `restore-log.md`) |
| Chưa chạy | — | Bật lại có khôi phục dữ liệu không; ma trận quyền WAREHOUSE từng quyền (cần Access Level/User — được phép theo Q-06, làm đợt tiếp); ảnh hưởng tới slot máy, Reset All Sold Count; app mobile (hoãn, Q-02) |

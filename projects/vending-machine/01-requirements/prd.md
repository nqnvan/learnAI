# PRD (dựng ngược) — Quản lý kho (Warehouse/Inventory) — CMS Pacific v1.12.0.153

- **Dự án**: vending-machine
- **Người viết**: ba
- **Ngày**: 2026-12-06
- **Trạng thái**: `Draft — suy ra từ UI, chờ đối chiếu proposal (Q-01)`
- **Nguồn**: `00-brief.md`, `00-exploration/site-map-and-impact.md`, `00-exploration/inventory-observations.md` (khám phá chỉ đọc, vai trò admin, UAT `https://pacific-fsp-uat.styl.solutions/`, 2026-12-06)

> **Cảnh báo về nguồn yêu cầu.** Chủ văn phòng chưa gửi proposal của tính năng. Toàn bộ tài liệu này được **dựng ngược từ UI quan sát được** và mọi yêu cầu đều mang nhãn ngầm **"(suy ra từ UI — chờ Q-01)"**. Mỗi quy tắc/AC ghi rõ nguồn:
> - **[Quan sát]** — đã thấy trực tiếp trên UI UAT (hành vi hiện tại). Không đồng nghĩa với "đúng theo proposal".
> - **[Giả định A-xx]** — giá trị mặc định đang dùng cho câu hỏi *không chặn* Q-xx; QA được viết TC nhưng bước phụ thuộc ghi "Chờ Q-xx".
> - **[Chờ Q-xx]** — câu hỏi *chặn*: không đoán, story phụ thuộc giữ `Draft`.
>
> Quy ước ID: story `US-xx`; AC `AC-xx-yy` (xx = số story, yy = số thứ tự); quy tắc nghiệp vụ toàn cục `BR-xx`; câu hỏi `Q-xx` (BA dùng Q-10 trở đi, Q-01..Q-09 là của PM); giả định `A-xx` cùng số với Q-xx.

## 1. Bối cảnh & mục tiêu

CMS Pacific (STYL Solutions) quản lý máy bán hàng tự động theo merchant / merchant group. Bản v1.12.0.153 bổ sung **quản lý kho trung tâm theo merchant**: nhập kho theo lô (batch) có hạn dùng, xuất kho cho operator đi châm máy hoặc hủy hàng, nhận hàng trả về từ máy/xe (Operator/Van Return), xem tồn kho và sổ cái biến động theo item, cùng nhóm quyền WAREHOUSE.

Mục tiêu nghiệp vụ suy ra:
1. Biết chính xác tồn kho từng item theo từng batch và hạn dùng.
2. Truy vết mọi biến động kho (ai, khi nào, phiếu nào, nhà cung cấp nào, ai nhận hàng).
3. Kiểm soát xuất kho / hàng trả về bằng bước duyệt (Pending → Approve/Cancel).
4. Bật kho theo từng merchant (`Inventory Support`) và giới hạn truy cập bằng quyền WAREHOUSE.

## 2. Phạm vi

| Trong phạm vi (theo `00-brief.md`) | Ngoài phạm vi |
|---|---|
| Suppliers; Stock In (Purchase In, Operator Return, type tùy biến); Stock Out (Withdraw, Write Off, type tùy biến); Approve/Cancel; Item Management (Warehouse Stock, Stock History, Inventory Image); Stock In/Out Types; Merchant `Inventory Support`; quyền WAREHOUSE + ITEM × admin/group/merchant; hồi quy I-01..I-07 | App mobile Operator / Terminal / Van (I-11, chờ Q-02); performance/security/pentest (chờ Q-03); I-08..I-10 chỉ smoke (Could); module không liên quan kho |

## 3. Thuật ngữ

| Thuật ngữ | Định nghĩa (suy ra) | Nguồn |
|---|---|---|
| **Warehouse / Kho** | Kho logic của một merchant (không thấy khái niệm nhiều kho/địa điểm). Chỉ tồn tại khi merchant bật `Inventory Support`. | [Quan sát] |
| **Inventory Support** | Cờ trên Merchant bật/tắt tính năng kho. Merchant lookup ở Stock In/Out chỉ trả merchant có cờ bật (`merchant/lookup?warehouseSupportOnly=1`). | [Quan sát] |
| **Supplier** | Nhà cung cấp hàng; chọn (tùy chọn, mặc định None) trên phiếu Stock In. | [Quan sát] |
| **Stock In (phiếu nhập)** | Phiếu làm tăng tồn kho. Số phiếu `SI-yyyyMMdd-nnnn`. Quyền gọi là "Sell-In Receipt"/"Warehouse Receipt". | [Quan sát] |
| **Stock In Type** | Loại phiếu nhập: hệ thống **Purchase In** (mua từ nhà cung cấp), **Operator Return** + type tùy biến theo merchant. | [Quan sát] |
| **Purchase In** | Nhập mua hàng từ supplier. | [Quan sát] |
| **Operator Return / Van Return (RET)** | Hàng operator mang từ máy/xe trả về kho. Số phiếu `RET-yyyyMMdd-nnnn`, trạng thái ban đầu `Pending`, cần Approve/Cancel. Có thể kèm dòng **Write Off** cho phần hàng hỏng/hết hạn. | [Quan sát]; ngữ nghĩa số lượng [Chờ Q-10] |
| **Stock Out (phiếu xuất)** | Phiếu làm giảm tồn kho. Số phiếu `SO-…`. Quyền gọi là "Sell Out". Trạng thái `Pending` → Approve/Cancel. | [Quan sát] |
| **Stock Out Type** | Loại phiếu xuất: hệ thống **Withdraw**, **Write Off** + type tùy biến theo merchant. | [Quan sát] |
| **Withdraw** | Operator lấy hàng khỏi kho để châm máy. Người nhận hàng hiển thị ở cột **Collected By** trong Stock History. | [Quan sát]; liên kết slot [Giả định A-19] |
| **Write Off** | Hủy/loại bỏ hàng (hỏng, hết hạn) — giảm tồn, không đi vào máy. Xuất hiện độc lập (SO) và kèm theo RET. | [Quan sát] |
| **Batch (lô)** | Một dòng item trên một phiếu nhập; định danh hiển thị bằng số phiếu nhập (Batch No. = Batch/Invoice No.). Có Expiry Date và **Remaining**. | [Quan sát] |
| **Remaining (Rem)** | Số lượng còn lại của batch sau các lần xuất. Danh sách Stock In hiển thị Remaining (không phải số nhập ban đầu). | [Quan sát] |
| **Carton / Unit Per Carton / Loose Quantity / Total Quantity** | Số thùng; số đơn vị mỗi thùng; số đơn vị lẻ; Total = Carton × Unit Per Carton + Loose (hệ thống tự tính, đơn vị "pcs"). | [Quan sát] (công thức: [Giả định A-27]) |
| **Warehouse Stock** | Tồn kho item = Σ Remaining các batch của item trong merchant. | [Quan sát] (đối chiếu 274 = Σ Rem coca 1) |
| **Stock History** | Sổ cái (ledger) biến động kho theo item: Date, Type, Quantity, Receipt #, Supplier, Performed By, Collected By. | [Quan sát] |
| **Performed By** | User tạo/thực hiện phiếu. | [Quan sát] |
| **Operator** | User nhận hàng ở phiếu Stock Out (trường bắt buộc `*`). | [Quan sát]; tập giá trị [Giả định A-14] |
| **Pending / Completed / Cancelled** | Trạng thái phiếu. | [Quan sát] |
| **Batch Selection** | Bước chọn batch (và số lượng mỗi batch) khi thêm item vào Stock Out, hiển thị "avail.". | [Quan sát]; thứ tự [Giả định A-11] |
| **Merchant Group** | Nhóm merchant; bộ lọc trên mọi màn kho; tài khoản vai trò group quản lý merchant trong group. | [Quan sát] bộ lọc; phạm vi dữ liệu [Chờ Q-22] |

## 4. Mô hình dữ liệu suy ra

> Tên thực thể/trường bằng tiếng Anh, là tên logic do BA đặt — **không phải** schema thật (không có mã nguồn/tài liệu API). API quan sát `/w/...` ghi "(giả định)".

| Thực thể | Trường chính | Ghi chú |
|---|---|---|
| `Merchant` | `merchantId`, `name`, `merchantGroupId`, `inventorySupport: bool` | [Quan sát] cột/toggle |
| `Supplier` | `supplierId`, `name`, `contactName`, `phone`, `email`, `address`, `status (Active/Inactive)`, `scope` | Trường ngoài `name` và trạng thái: [Giả định A-26] |
| `StockTransactionType` | `typeId`, `name`, `direction (IN/OUT)`, `isSystem`, `merchantId (null nếu hệ thống)` | [Quan sát] type theo merchant; ràng buộc tên [Giả định A-20] |
| `StockInReceipt` | `receiptNo` (Batch/Invoice No.), `merchantId`, `typeId`, `receiptDate`, `receiptTime`, `supplierId?`, `description`, `status`, `performedBy`, `createdAt` | [Quan sát]; `createdAt` tách `receiptDate` [Giả định A-25] |
| `Batch` (= dòng phiếu nhập) | `batchId`, `receiptNo`, `itemId`, `unitPrice`, `cartonQty`, `unitPerCarton`, `looseQty`, `receivedQty` (=Total), `remainingQty`, `expiryDate` | [Quan sát] |
| `ReturnReceipt` (RET) | như `StockInReceipt` với type Operator Return; dòng: `itemId`, `returnedQty`, `writeOffQty`, `expiryDate`, `operatorId?` | Ngữ nghĩa số lượng [Chờ Q-10] |
| `StockOutReceipt` | `receiptNo` (SO-…), `merchantId`, `typeId`, `receiptDate`, `operatorId`, `description`, `status`, `performedBy`, `approvedBy?`, `approvedAt?` | [Quan sát] trừ `approvedBy/At` [Giả định A-15] |
| `StockOutLine` | `itemId`, `requiredQty`, `allocations[] {batchId, qty}` | [Quan sát] Batch Selection |
| `StockLedgerEntry` (Stock History) | `itemId`, `merchantId`, `date`, `type`, `quantity`, `receiptNo`, `supplierId?`, `performedBy`, `collectedBy?` | [Quan sát]; dòng nào được ghi (Pending/Cancelled?) [Chờ Q-10] |
| `Item` (đã có) | `itemId`, `merchantId`, SKU/UPC/EAN, `name`, `description`, `unitPrice`, ảnh, **`inventoryImage`** (mới) | [Quan sát] |
| `Slot` (đã có) | `machineId`, `slotNo`, `itemId`, `capacity`, `alertLevel`, `soldQuantity`, `stockSyncStatus` | [Quan sát]; quan hệ với kho [Giả định A-19] |

Quan hệ:
```
Merchant 1─n StockInReceipt 1─n Batch n─1 Item
Merchant 1─n StockOutReceipt 1─n StockOutLine 1─n Allocation n─1 Batch
Merchant 1─n StockTransactionType (custom) ; type hệ thống dùng chung
Item 1─n StockLedgerEntry ; Warehouse Stock(Item) = Σ Batch.remainingQty
```

## 5. Luồng trạng thái phiếu

```mermaid
stateDiagram-v2
  [*] --> Completed: Stock In Purchase In / type tùy biến (A-15)
  [*] --> Pending: RET (Operator Return) [Quan sát]
  [*] --> Pending: Stock Out mọi type [Quan sát]
  Pending --> Completed: Approve (quyền Approve Sell-Out / Manage Van Return)
  Pending --> Cancelled: Cancel
  Completed --> [*]
  Cancelled --> [*]
```

| Loại phiếu | Trạng thái khi tạo | Tác động tồn khi tạo | Khi Approve | Khi Cancel | Nguồn |
|---|---|---|---|---|---|
| SI – Purchase In / type tùy biến | `Completed` | +Total vào batch mới | — | Không cho Cancel phiếu Completed (A-24) | Trạng thái: [Quan sát]; không Cancel: [Giả định A-15, A-24] |
| RET – Operator Return | `Pending` | Không đổi tồn (A-16) | + số trả về (trừ phần Write Off) — [Chờ Q-10] | Không đổi tồn | [Quan sát] Pending/Approve/Cancel |
| SO – Withdraw / Write Off / tùy biến | `Pending` | Không trừ Remaining; số lượng bị "giữ chỗ" khỏi avail. (A-16) | −Σ allocation khỏi từng batch | Giải phóng giữ chỗ, tồn không đổi | [Quan sát] Pending/Approve/Cancel; tác động: [Giả định A-16] |

Chuyển trạng thái chỉ một chiều; `Completed` và `Cancelled` là trạng thái cuối (A-24).

## 6. Quy tắc nghiệp vụ

| ID | Quy tắc | Nguồn |
|---|---|---|
| BR-01 | Tính năng kho chỉ khả dụng cho merchant bật `Inventory Support`; merchant lookup ở Stock In/Out chỉ liệt kê merchant có cờ bật. | [Quan sát] |
| BR-02 | Mỗi phiếu thuộc đúng một merchant; Merchant bắt buộc trên cả Stock In và Stock Out (Stock In hiện thiếu dấu `*` — O-02/O-17). | [Quan sát] + [Giả định A-28] |
| BR-03 | Danh sách Type phụ thuộc Merchant; chọn Type khi chưa chọn Merchant → toast "Please choose a Merchant first.". | [Quan sát] |
| BR-04 | Type gồm type hệ thống (IN: Purchase In, Operator Return; OUT: Withdraw, Write Off) dùng chung và type tùy biến riêng của merchant; type tùy biến tạo được ngay trong form ("+ Create new type…"). | [Quan sát] |
| BR-05 | Tên type tùy biến: bắt buộc, cắt khoảng trắng hai đầu, 1–50 ký tự, không trùng (không phân biệt hoa thường) với type khác cùng merchant + cùng chiều, kể cả tên type hệ thống. | [Giả định A-20] |
| BR-06 | Batch/Invoice No. để trống → hệ thống tự sinh `SI-yyyyMMdd-nnnn` (nhập), `RET-yyyyMMdd-nnnn` (trả về), `SO-yyyyMMdd-nnnn` (xuất); `yyyyMMdd` = ngày tạo; `nnnn` tăng dần theo ngày. | Định dạng SI/RET: [Quan sát]; định dạng SO và cơ sở sequence: [Giả định A-13] |
| BR-07 | Số phiếu duy nhất **trong phạm vi một merchant** (hai merchant có thể cùng số); nhập tay trùng số trong cùng merchant → báo lỗi. | Trùng giữa merchant: [Quan sát O-07]; quy tắc: [Giả định A-13] |
| BR-08 | Phiếu nhập phải có ≥ 1 item; nếu không → "Please add at least 1 item to submit.". Phiếu xuất tương tự. | [Quan sát] Stock In; Stock Out [Giả định A-27] |
| BR-09 | Total Quantity = Quantity (Carton) × Unit Per Carton + Loose Quantity, hệ thống tự tính, không cho sửa tay; các số là số nguyên ≥ 0; Total > 0. | Tự tính: [Quan sát]; công thức & ràng buộc: [Giả định A-27] |
| BR-10 | Expiry Date tùy chọn; nếu nhập phải **lớn hơn** Receipt Date. | [Giả định A-12] (O-14 cho phép Expiry = ngày nhập) |
| BR-11 | Mỗi dòng item của phiếu nhập Completed/Approved tạo một batch với `receivedQty` = Total, `remainingQty` = Total. | [Quan sát] (gián tiếp qua Remaining) |
| BR-12 | Warehouse Stock của item = Σ `remainingQty` của mọi batch thuộc item trong merchant (gồm cả batch hết hạn, có đánh dấu). | Σ Remaining: [Quan sát]; tính cả hết hạn: [Giả định A-11] |
| BR-13 | Tồn kho đối soát: Warehouse Stock = Σ nhập đã hiệu lực − Σ xuất đã hiệu lực theo Stock History; sai lệch phải = 0. | Yêu cầu bất biến (brief mục tiêu 3); ngữ nghĩa dòng RET/Write Off và dòng nào được ghi: **[Chờ Q-10]** |
| BR-14 | Stock Out không được xuất vượt "avail." của batch đã chọn, cũng không vượt tổng avail. của item; avail. = Remaining − số đang giữ chỗ bởi SO Pending khác. | Không vượt: yêu cầu hiển nhiên (O-12 nghi bug); giữ chỗ: [Giả định A-16] |
| BR-15 | Thứ tự gợi ý batch khi xuất: **FEFO** (hạn dùng sớm nhất trước; không có hạn xếp cuối; cùng hạn → FIFO theo ngày nhập). Người dùng được chọn batch khác. | [Giả định A-11] (O-13: hiện không theo FEFO) |
| BR-16 | Batch đã hết hạn (Expiry < hôm nay): **không** được chọn cho Withdraw / type tùy biến; **được** chọn cho Write Off; hiển thị nhãn "Expired". | [Giả định A-11] (O-13: hiện cho chọn) |
| BR-17 | Operator bắt buộc trên Stock Out; "— None —" không hợp lệ; danh sách Operator = user active thuộc merchant (gồm tài khoản merchant) hoặc thuộc group quản lý merchant đó. | Bắt buộc `*`: [Quan sát]; tập giá trị/None: [Giả định A-14] |
| BR-18 | Phiếu RET và mọi phiếu SO tạo ra ở trạng thái `Pending`; chỉ tác động tồn khi Approve; Cancel không tác động tồn. Phiếu SI Purchase In / type tùy biến `Completed` ngay khi tạo. | Pending/Approve/Cancel: [Quan sát]; thời điểm tác động & SI completed ngay: [Giả định A-15, A-16] |
| BR-19 | Chỉ phiếu `Pending` mới có nút Approve/Cancel; `Completed`/`Cancelled` không sửa, không hủy; điều chỉnh sai sót bằng phiếu nhập/xuất mới. | Nút trên Pending: [Quan sát]; còn lại: [Giả định A-24] |
| BR-20 | Approve SO thất bại nếu tại thời điểm duyệt Remaining của batch không đủ (dù đã giữ chỗ) — phiếu giữ `Pending`, báo lỗi. | [Giả định A-16, A-30] |
| BR-21 | Mỗi biến động tồn ghi một dòng Stock History: Date (= Receipt Date + Time), Type, Quantity (có dấu: nhập +, xuất −), Receipt #, Supplier (nếu có), Performed By, Collected By (= Operator của SO). | Cột: [Quan sát]; dấu, nguồn Date, Collected By = Operator: [Giả định A-25]; dòng Pending/Cancelled: [Chờ Q-10] |
| BR-22 | Danh sách Stock In hiển thị Remaining của từng batch; màn chi tiết hiển thị cả Received và Remaining. | Danh sách: [Quan sát O-04]; chi tiết: [Giả định A-25] |
| BR-23 | Danh sách phiếu sắp xếp theo Receipt Date + Time giảm dần; hiển thị ngày giờ thống nhất với Stock History. | [Giả định A-25] (O-06 lệch) |
| BR-24 | Không xóa được item còn Warehouse Stock > 0 hoặc đang có trong phiếu `Pending`; thông báo rõ lý do. | [Giả định A-18] |
| BR-25 | Tắt `Inventory Support`: bị chặn nếu merchant còn phiếu `Pending`; nếu còn tồn > 0 → hộp thoại xác nhận; sau khi tắt dữ liệu kho được giữ nguyên, merchant biến mất khỏi lookup Stock In/Out; bật lại thấy dữ liệu cũ. | [Giả định A-17] |
| BR-26 | Giao dịch bán trên máy **không** trừ tồn kho (chỉ ảnh hưởng tồn slot/Sold Quantity); Withdraw trên web **không** tự cập nhật slot; Reset All Sold Count không ảnh hưởng kho. | Stock History không có dòng bán: [Quan sát]; quy tắc: [Giả định A-19] |
| BR-27 | Supplier: tên bắt buộc, duy nhất trong phạm vi merchant (không phân biệt hoa thường); trạng thái Active/Inactive; supplier Inactive không xuất hiện trong dropdown phiếu mới nhưng vẫn hiển thị trên phiếu cũ. | [Giả định A-26] |
| BR-28 | Truy cập mọi màn/hành động kho yêu cầu quyền WAREHOUSE tương ứng (mục 7); truy cập URL trực tiếp khi không có quyền → chặn (không hiển thị dữ liệu, không thực hiện được hành động ở API). | Tên quyền: [Quan sát]; giá trị theo vai trò: **[Chờ Q-21]** |
| BR-29 | Phạm vi dữ liệu: admin thấy mọi merchant; group chỉ merchant trong group mình; merchant chỉ dữ liệu của mình — áp dụng cho danh sách, chi tiết, lookup, Stock History, Supplier, Type. | **[Chờ Q-22]** |
| BR-30 | Tách bạch nhiệm vụ (người tạo phiếu có được tự Approve). | **[Chờ Q-23]** |
| BR-31 | Hai thao tác đồng thời trên cùng batch (2 SO Approve cùng lúc) không được làm Remaining âm hoặc trừ trùng. | [Giả định A-30] |

## 7. Ma trận quyền WAREHOUSE + ITEM × vai trò

Tên quyền lấy nguyên văn từ Access Level ([Quan sát]). Giá trị mặc định theo vai trò **chưa biết** → "Chờ Q-21" (câu hỏi **chặn**). Cột admin: tài khoản khám phá (admin) truy cập được mọi màn kho, nhưng chưa rõ do vai trò hay do Access Level được gán.

| # | Quyền (nguyên văn) | Chức năng bảo vệ (suy ra) | admin | group | merchant |
|---|---|---|---|---|---|
| P-01 | View Warehouse Receipt | Xem danh sách/chi tiết Stock In (SI, RET) | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-02 | Create Sell-In Receipt | Tạo phiếu Stock In | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-03 | View Inventory Transaction of Item | Xem Stock History (và Warehouse Stock?) trong Item Management | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-04 | View Supplier | Xem danh sách Supplier | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-05 | Create Supplier | Tạo Supplier (sửa/đổi trạng thái dùng quyền nào? — O-19) | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-06 | Can view Sell Out list | Xem danh sách/chi tiết Stock Out | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-07 | Can create new Sell Out | Tạo phiếu Stock Out | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-08 | Manage Van Return Receipts | Approve/Cancel phiếu RET (và tạo RET?) | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-09 | Approve Sell-Out Receipts | Approve/Cancel phiếu Stock Out | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-10 | Can manage Stock In/Out Types | Tạo (sửa/xóa?) type tùy biến | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |
| P-11 | ITEM (nhóm quyền item — tên chi tiết chưa ghi nhận) | Xem/thêm/sửa/xóa item, Inventory Image | Có (quan sát, chờ Q-21) | Chờ Q-21 | Chờ Q-21 |

Câu hỏi phân quyền đi kèm (đều thuộc Q-21, Q-22, Q-23): quyền nào bảo vệ **Edit Supplier**; Stock In thường có cần duyệt không / quyền nào; Cancel dùng chung quyền với Approve không; tự duyệt phiếu của mình; phạm vi dữ liệu group/merchant.

## 8. Tính năng bị ảnh hưởng

| # | Tính năng | Cách bị ảnh hưởng | Rủi ro | Story phủ | Câu hỏi |
|---|---|---|---|---|---|
| I-01 | Item Management (CRUD item) | Cột Warehouse Stock, Stock History, Inventory Image; xóa/inactive item còn tồn; O-11 Description "undefined" | Cao | US-10, US-11, US-15 | Q-18 |
| I-02 | Merchant (list/add/edit) | Toggle Inventory Support; lookup chỉ merchant có kho | Cao | US-12 | Q-17 |
| I-03 | Machine Slots | Withdraw ↔ châm máy; Sold Quantity, Capacity, Alert Level; Reset All Sold Count; Stock Sync Status | Cao | US-16 (phần web), US-17 (đầu-cuối) | Q-19, Q-02 |
| I-04 | Analytic Transactions / bán hàng | Bán có trừ kho không | TB | US-16 | Q-19 |
| I-05 | Notification Setting (low stock) | Cảnh báo slot/máy cũ còn chạy; chưa có cảnh báo tồn kho thấp/sắp hết hạn | TB | US-16 | Q-29 |
| I-06 | Access Level / Users | Nhóm quyền WAREHOUSE; Operator/Collected By là user | Cao | US-13, US-07 | Q-21, Q-23, Q-14 |
| I-07 | Merchant Group | Bộ lọc group; group chỉ thấy merchant của group | TB | US-14 | Q-22 |
| I-08 | Validator Program (Item Limited) | Dùng item; item bị xóa/inactive | Thấp | US-15 (smoke) | Q-18 |
| I-09 | Machine list (trạng thái slot thấp) | Trạng thái sau Withdraw/châm | Thấp–TB | US-16 (smoke) | Q-19 |
| I-10 | Service Log – Parts | Catalog linh kiện riêng, không thuộc kho | Thấp | Ngoài phạm vi (A-29) | Q-29 |
| I-11 | App Operator / Terminal / Van | RET từ app, Collected By, Stock Sync | Cao (chưa thấy) | US-17 (Draft) | Q-02 |

## 9. Danh sách user story

| ID | Tiêu đề | Ưu tiên | Trạng thái | Câu hỏi chặn |
|---|---|---|---|---|
| US-01 | Quản lý Supplier (danh sách, tạo, sửa, trạng thái) | Should | Ready | — |
| US-02 | Stock In — tạo phiếu nhập (thông tin phiếu, số phiếu tự sinh) | Must | Ready | — |
| US-03 | Stock In — thêm item: carton/loose/total, đơn giá, hạn dùng | Must | Ready | — |
| US-04 | Quản lý Stock In/Out Types (hệ thống + tùy biến, tạo trong form) | Should | Ready | — |
| US-05 | Stock In — danh sách, bộ lọc, chi tiết | Must | Ready | — |
| US-06 | Operator Return (RET) — Pending → Approve/Cancel, kèm Write Off | Must | **Draft** | Q-10 |
| US-07 | Stock Out — tạo phiếu (Withdraw/Write Off/tùy biến, Operator) | Must | Ready | — |
| US-08 | Stock Out — chọn batch & kiểm tra không vượt tồn, hạn dùng | Must | Ready | — |
| US-09 | Stock Out — danh sách, chi tiết, Approve/Cancel | Must | Ready | — |
| US-10 | Item Management — Warehouse Stock (Σ Remaining theo batch) | Must | Ready | — |
| US-11 | Item Management — Stock History (ledger) & đối soát | Must | **Draft** | Q-10 |
| US-12 | Merchant — bật/tắt Inventory Support | Must | Ready | — |
| US-13 | Phân quyền WAREHOUSE + ITEM theo Access Level | Must | **Draft** | Q-21, Q-23 |
| US-14 | Phạm vi dữ liệu kho theo vai trò admin/group/merchant | Must | **Draft** | Q-22 |
| US-15 | Hồi quy Item Management CRUD khi có kho (+ Validator Program) | Must | Ready | — |
| US-16 | Hồi quy Machine Slots / Transactions / Notification khi có kho | Should | Ready | — |
| US-17 | Luồng đầu-cuối với app Operator/Van/Terminal | Could | **Draft** | Q-02 |

Tổng: 17 story (12 Ready, 5 Draft), 186 AC.

**Ràng buộc thực thi (Q-06 của PM, trả lời một phần 2026-12-06)**: được tạo dữ liệu `QA-AUTO-` và Approve/Cancel phiếu trên merchant-demo-1/2; **chưa** được bật/tắt Inventory Support, sửa/tạo Access Level & User, Reset All Sold Count, sửa slot/Notification Setting → các AC tương ứng ở US-12, US-13, US-16 viết TC được nhưng thực thi `Blocked (Q-06)`.

## 10. Yêu cầu phi chức năng (giả định — A-30)

- **Hiệu năng**: danh sách phiếu/Supplier/Item (≤ 1.000 bản ghi mỗi merchant) tải trang đầu ≤ 3 s; Stock History ≤ 3 s với ≤ 500 dòng; submit phiếu ≤ 3 s. (Không đo tải — perf ngoài phạm vi, chờ Q-03.)
- **Toàn vẹn dữ liệu**: thao tác tạo/Approve phiếu là nguyên tử (hoặc toàn bộ dòng thành công hoặc không dòng nào); không cho Remaining âm; chống double-submit (bấm Submit/Approve 2 lần chỉ tạo/duyệt 1 lần) — BR-31.
- **Kiểm toán**: mọi phiếu lưu Performed By, thời điểm tạo; Approve/Cancel lưu người và thời điểm (A-15).
- **Phân quyền**: kiểm tra quyền ở cả UI và API (BR-28); phạm vi dữ liệu BR-29.
- **Nội dung/UI**: thuật ngữ thống nhất Stock In / Stock Out / Operator Return trên menu, quyền, thông báo (O-16, A-28); trường bắt buộc có dấu `*` (O-02).
- **Múi giờ**: ngày giờ hiển thị theo múi giờ cấu hình của hệ thống, thống nhất giữa danh sách và Stock History (O-06, A-25).

## 11. Rủi ro cần QA chú ý

| Mức | Hạng mục | Lý do |
|---|---|---|
| Cao | Đối soát tồn (US-10, US-11, US-06) | O-03 lệch 31 đơn vị trên coca 1; chưa rõ ngữ nghĩa RET/Write Off (Q-10) |
| Cao | Batch & hạn dùng (US-08, US-03) | O-12 nhập vượt avail. không báo lỗi; O-13 cho chọn batch hết hạn, không FEFO; O-14 Expiry = ngày nhập |
| Cao | Approve/Cancel & đồng thời (US-09, US-06) | Thời điểm trừ/cộng tồn, giữ chỗ, double-approve (A-16, A-30) |
| Cao | Phân quyền & phạm vi dữ liệu (US-13, US-14) | 10 quyền × 3 vai trò chưa có kỳ vọng (Q-21..Q-23); truy cập URL/API trực tiếp |
| TB | Inventory Support toggle (US-12), xóa item còn tồn (US-15) | Mất dấu dữ liệu tồn / phiếu Pending mồ côi |
| TB | Số phiếu (US-02) | O-07 trùng số giữa merchant; nhập tay trùng |

## 12. Truy vết phát hiện O-xx

| O-xx | Story / BR | Q-xx |
|---|---|---|
| O-01 | Ngoài phạm vi kho (xác thực) — để QA ghi bug UX | — |
| O-02, O-17 | US-02 (AC-02-05), BR-02 | Q-28 |
| O-03 | US-06, US-11, BR-13 | Q-10 |
| O-04 | US-05, BR-22 | Q-25 |
| O-05, O-13 | US-08, US-10, BR-15, BR-16 | Q-11 |
| O-06 | US-05, US-11, BR-23 | Q-25 |
| O-07 | US-02, BR-07 | Q-13 |
| O-08 | US-04, BR-05 | Q-20 |
| O-09 | US-06, US-09, BR-18 | Q-15 |
| O-10 | US-14 (dữ liệu group) | Q-22 |
| O-11 | US-15 | — (bug) |
| O-12 | US-08, BR-14 | — (bug nếu tái hiện) |
| O-14 | US-03, BR-10 | Q-12 |
| O-15 | US-07, BR-17 | Q-14 |
| O-16 | BR (NFR nội dung) | Q-28 |
| O-18 | US-05, US-09 | Q-25 |
| O-19 | US-01, US-13 | Q-21 |
| O-20 | US-08 (tìm item gần đúng — theo thiết kế) | — |

## 13. Giả định (chờ xác nhận)

Tổng hợp; chi tiết và đề xuất ở `open-questions.md`.

| Mã | Giá trị đang dùng | Chờ |
|---|---|---|
| A-01 (PM) | UI hiện tại là yêu cầu tạm | Q-01 |
| A-11 | FEFO; batch hết hạn chỉ cho Write Off; vẫn tính vào Warehouse Stock có nhãn Expired | Q-11 |
| A-12 | Expiry tùy chọn; nếu có phải > Receipt Date | Q-12 |
| A-13 | Số phiếu duy nhất theo merchant; sequence theo merchant + ngày; SO-yyyyMMdd-nnnn | Q-13 |
| A-14 | Operator bắt buộc, không None; user active của merchant/group | Q-14 |
| A-15 | SI completed ngay; RET & SO Pending; lưu người/thời điểm duyệt | Q-15 |
| A-16 | Tác động tồn khi Approve; SO Pending giữ chỗ avail. | Q-16 |
| A-17 | Tắt Inventory Support: chặn khi có Pending; xác nhận khi còn tồn; giữ dữ liệu | Q-17 |
| A-18 | Không xóa item còn tồn/Pending | Q-18 |
| A-19 | Bán không trừ kho; Withdraw không tự cập nhật slot | Q-19 |
| A-20 | Tên type 1–50 ký tự, không trùng | Q-20 |
| A-24 | Completed/Cancelled bất biến | Q-24 |
| A-25 | Danh sách Remaining, chi tiết Received+Remaining; sắp theo Receipt Date+Time desc | Q-25 |
| A-26 | Supplier: tên duy nhất theo merchant, Active/Inactive | Q-26 |
| A-27 | Số nguyên ≥ 0, Total > 0, tối đa 999.999; Unit Price ≥ 0, 2 chữ số thập phân, tùy chọn | Q-27 |
| A-28 | Merchant bắt buộc ở Stock In; thuật ngữ theo menu | Q-28 |
| A-29 | Cảnh báo tồn kho/hết hạn mức kho và Service Log Parts ngoài phạm vi | Q-29 |
| A-30 | NFR mục 10 | Q-30 |

## 14. Lịch sử thay đổi

| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo PRD dựng ngược từ UI (Draft — chờ đối chiếu proposal Q-01) | ba |

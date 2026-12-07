# Bản đồ toàn bộ web & phân tích ảnh hưởng của tính năng Warehouse

- Môi trường: UAT `https://pacific-fsp-uat.styl.solutions/CMS/` — CMS v1.12.0.153 (Angular SPA, API `/w/...`)
- Khám phá: 2026-12-06, tài khoản vai trò **admin**, chỉ đọc (không tạo/sửa/xóa dữ liệu)
- Chi tiết quan sát riêng phần kho: `inventory-observations.md`
- Chưa khám phá: góc nhìn tài khoản **group** và **merchant** (để QA thực thi test phân quyền); ứng dụng mobile/terminal (ngoài web)

## 1. Bản đồ menu (40 màn hình)

| Menu | Màn hình | Route | Liên quan kho? |
|---|---|---|---|
| Main | Dashboard | `/CMS/dashboard` | Gián tiếp (giao dịch) |
| Main | Machine Location | `/CMS/machinelocation` | Không |
| Main | Franchisee Info | `/CMS/integration/franchisee/info` | Không (invoice terminal) |
| Main | System Config | `/CMS/systemconfig/setting` | Không (MDR) |
| Merchant | Merchant Groups | `/CMS/merchant/groups` | Gián tiếp (lọc theo group) |
| Merchant | Merchant List | `/CMS/merchant/list` | **Có — cột/toggle `Inventory Support`** |
| Merchant | Add Merchant | `/CMS/merchant/add` | Có (bật Inventory Support khi tạo?) |
| Merchant | Add Merchant Invoice | `/CMS/merchant/invoice/add` | Không (invoice terminal, "Quantity" là số terminal) |
| Inventory | **Item Management** | `/CMS/machine/items` | **Lõi** — Warehouse Stock, Stock History, Inventory Image |
| Inventory | **Suppliers** | `/CMS/inventory/suppliers` | **Lõi** |
| Inventory | **Stock In** (+ Add, chi tiết) | `/CMS/inventory`, `/CMS/inventory/add` | **Lõi** |
| Inventory | **Stock Out** (+ Add, chi tiết) | `/CMS/inventory/sellout/list`, `/sellout/add` | **Lõi** |
| Vending Machine | Machine Models | `/CMS/machine/model/list` | Gián tiếp (Total Slot) |
| Vending Machine | Machines | `/CMS/machine/list` | **Có — trạng thái tồn slot thấp, Reset All Sold Count** |
| Vending Machine | Setting Slots | `/CMS/machine/slot/{id}` | **Có — Capacity, Alert Level, Item, Sold Quantity, Stock Sync Status** |
| Vending Machine | Add Machine | `/CMS/machine/add` | Không |
| Operations | Terminals / Deployment / Assign | `/CMS/operation/terminal…` | Gián tiếp (Stock Sync qua terminal) |
| Operations | Membership / Member | `/CMS/operation/membership`, `/member` | Không |
| Operations | **Notification Setting** | `/CMS/operation/notificationsetting` | **Có — cảnh báo tồn thấp: slot thấp / tất cả slot thấp / tổng tồn máy thấp** |
| Operations | Promotion | `/CMS/operation/promotion` | Không |
| Operations | Validator Program / Code | `/CMS/operation/vadidatorprogram`, `/vadidatorcode` | Gián tiếp (Item Limited — dùng item) |
| Analytic | **Transactions** | `/CMS/analytic/transaction` | **Có — bán hàng theo slot/item (làm giảm tồn máy)** |
| Analytic | Member Report / Merchant & Franchisee Invoice | `/CMS/analytic/...` | Không |
| Users | **Access Level** | `/CMS/user/accesslevel/manage`, `/edit/{id}` | **Có — nhóm quyền WAREHOUSE (10 quyền) + ITEM** |
| Users | Users / Add User / Technician Assignment | `/CMS/user/...` | Có (Operator/Collected by của Stock Out là user) |
| Service | Service Log Portal + Catalogs (Service Types, Issue Found, Actions, **Parts**, Measurements) | `/CMS/service-log/...` | Gián tiếp (Parts — linh kiện, chưa thấy gắn kho) |
| Advertise | Merchant Ads / Machine Ads | `/CMS/advertise/...` | Không |

## 2. Mô hình nghiệp vụ suy ra từ UI (cần BA xác nhận với proposal)

```
Supplier ──Purchase In / custom type──▶ [Stock In: SI-*] ──▶ Batch (theo Merchant, Item, Carton×UnitPerCarton+Loose, Expiry)
Máy/Operator ──Operator Return (Van Return)──▶ [RET-*] (Pending → Approve/Cancel) ──▶ Batch (+ Write Off phần hỏng)
Batch ──Withdraw (Operator lấy hàng đi châm máy) / Write Off / custom type──▶ [Stock Out: SO-*] (Pending → Approve/Cancel)
Warehouse Stock (Item Management) = Σ Remaining của các batch
Slot máy: Capacity, Alert Level, Sold Quantity ◀── giao dịch bán (Analytic Transactions); Stock Sync Status qua terminal
```

- Kho được bật theo **merchant** (`Inventory Support`; API `merchant/lookup?warehouseSupportOnly=1`).
- Stock In/Out Type: hệ thống (Purchase In, Operator Return, Withdraw, Write Off) + **type tùy biến theo merchant** (tạo ngay trong form; quyền "Can manage Stock In/Out Types").
- Quyền WAREHOUSE: View Warehouse Receipt · Create Sell-In Receipt · View Inventory Transaction of Item · View Supplier · Create Supplier · Can view Sell Out list · Can create new Sell Out · Manage Van Return Receipts · Approve Sell-Out Receipts · Can manage Stock In/Out Types.

## 3. Ma trận ảnh hưởng (feature nào bị tác động bởi Warehouse)

| # | Tính năng bị ảnh hưởng | Cách bị ảnh hưởng | Mức rủi ro | Cần test hồi quy |
|---|---|---|---|---|
| I-01 | **Item Management** (CRUD item) | Thêm cột Warehouse Stock, Stock History, Inventory Image. Xóa/Inactive item khi còn tồn kho? Đổi merchant của item? | **Cao** | Thêm/sửa/xóa item có & không có tồn; filter, sort, phân trang |
| I-02 | **Merchant** (list/add/edit) | Toggle Inventory Support bật/tắt kho; tắt khi còn tồn/phiếu Pending thì sao? Merchant lookup ở Stock In/Out chỉ lấy merchant có kho | **Cao** | Bật/tắt toggle; merchant không hỗ trợ kho không xuất hiện ở Stock In/Out |
| I-03 | **Machine Slots** (`/machine/slot`) | Withdraw → châm máy; Sold Quantity, Capacity, Alert Level; **Reset All Sold Count**; Stock Sync Status | **Cao** | Đối soát số Withdraw với tồn slot; reset sold count không làm sai kho |
| I-04 | **Analytic Transactions** / bán hàng trên máy | Giao dịch bán làm giảm tồn slot (không trực tiếp tồn kho?) — cần xác nhận có trừ kho hay không | TB | Một giao dịch bán → tồn slot / kho thay đổi đúng quy tắc |
| I-05 | **Notification Setting** (low stock) | Cảnh báo tồn thấp hiện chỉ ở mức slot/máy; chưa thấy cảnh báo **tồn kho thấp / sắp hết hạn** | TB | Cảnh báo cũ vẫn chạy; có cần cảnh báo kho mới? |
| I-06 | **Access Level / Users** | Nhóm quyền WAREHOUSE mới; Operator/Collected By là user; vai trò admin/group/merchant thấy dữ liệu khác nhau | **Cao** | Ma trận quyền 10 quyền × 3 vai trò; truy cập URL trực tiếp khi không có quyền |
| I-07 | **Merchant Group** | Bộ lọc theo group ở mọi màn kho; group admin chỉ thấy merchant của group | TB | Tài khoản group chỉ thấy dữ liệu group mình |
| I-08 | **Validator Program** (Item Limited) | Dùng item; xóa/inactive item có ảnh hưởng chương trình? | Thấp | Hồi quy chọn item |
| I-09 | **Machine list** (trạng thái slot thấp) | Hiển thị "All slots are low level"/"Total stock of machine is low" — liên quan châm hàng từ kho | Thấp–TB | Trạng thái cập nhật sau Withdraw/châm |
| I-10 | **Service Log – Parts** | Linh kiện (parts) hiện là catalog riêng, không thuộc kho — xác nhận có nằm ngoài phạm vi | Thấp | Ngoài phạm vi trừ khi proposal nói khác |
| I-11 | **Ứng dụng Operator/Terminal (ngoài web)** | Withdraw có "Collected by" (operator), RET "Van Return" có vẻ đến từ app/van; Stock Sync qua terminal | **Cao** (chưa thấy) | Cần thông tin app mobile/terminal để test đầu-cuối |

## 4. Phát hiện bổ sung khi khám phá toàn web

| # | Quan sát | Màn hình | Loại |
|---|---|---|---|
| O-11 | Form **Edit Item** hiển thị Description = chữ **"undefined"** khi item chưa có mô tả | Item Management → Edit | Bug UI (TB) — có thể lưu "undefined" vào DB nếu bấm Save |
| O-12 | Stock Out — Add Item: nhập **Required Quantity 300 > 274 avail.** không báo lỗi tức thì, nút Add vẫn bật | Stock Out → Add Item | Nghi bug validation (cần thử bấm Add/Submit trong lúc test) |
| O-13 | Danh sách batch khi xuất kho cho chọn **batch đã hết hạn** (Exp 2026-11-27, 2026-11-28) và tính vào "avail."; thứ tự gợi ý không theo FEFO (lô hết hạn nằm cuối) | Stock Out → Batch Selection | Nghi bug nghiệp vụ (High nếu proposal yêu cầu FEFO/chặn hết hạn) |
| O-14 | Batch SI-20261127-0002 có **Expiry = ngày nhập (2026-11-27)** — form Stock In cho phép hạn dùng ≤ ngày nhập? | Stock In | Nghi bug validation |
| O-15 | Operator ở Stock Out gồm cả **tài khoản merchant** ("merchant-demo-2") và có lựa chọn "— None —" dù trường bắt buộc `*` | Stock Out → Add | Câu hỏi nghiệp vụ / validation |
| O-16 | Thuật ngữ không thống nhất: Stock In ↔ "Sell-In Receipt"; Stock Out ↔ "Sell Out"; Operator Return ↔ "Van Return" (quyền) | Access Level vs Inventory | Bug nội dung (thấp) |
| O-17 | Stock In: Merchant không có `*` nhưng Stock Out: `Merchant *` — không nhất quán | Stock In vs Stock Out | Bug UI (thấp) — bổ sung O-02 |
| O-18 | Phân trang mặc định khác nhau: Stock In 20/trang, Stock Out 10/trang; danh sách Stock Out chỉ hiện ngày (không có giờ) | Stock In/Out | Thấp |
| O-19 | Quyền WAREHOUSE có "Create Supplier" nhưng không có "Edit Supplier"; có "Approve Sell-Out" nhưng không thấy quyền duyệt Stock In thường | Access Level | Câu hỏi phân quyền |
| O-20 | Tìm item "coca 1" trả về cả coca 2/3/4 (tìm gần đúng) | Stock Out → Add Item | Thấp / theo thiết kế |

## 5. Khám phá theo vai trò (2026-12-06)

| Vai trò | Menu Inventory hiển thị | Truy cập URL trực tiếp `/CMS/inventory`, `/inventory/add`, `/inventory/suppliers`, `/inventory/sellout/list` | Ghi chú |
|---|---|---|---|
| admin (franchisee) | Item Management, Suppliers, Stock In, Stock Out | Vào được, thấy dữ liệu mọi merchant | Thấy cả Access Level, nhóm quyền WAREHOUSE |
| group (`grouptest`, group id 19) | **Chỉ Item Management** | **Vào được cả 4 màn** (kể cả form Add Stock In, nút Add Supplier / Add new Stock Out) — dữ liệu rỗng; API `/w/warehouse/receipt/list`, `/w/supplier/list`, `/w/warehouse/sellout/manage` trả **200** (không 403) | Group này không có merchant nào bật Inventory Support (`merchant/lookup?warehouseSupportOnly=1` → `[]`). Access Level thì bị chặn đúng (`/CMS/noperms`) |
| merchant (`pulsemode01`, Pulse VM v16) | Chỉ Item Management | **Bị chặn** → `/CMS/noperms?reason=warehouseSupport`: "Inventory Support is not enabled for your merchant. Please contact your Franchisee to enable it." | Merchant này chưa bật Inventory Support |

### Phát hiện theo vai trò
| # | Quan sát | Loại |
|---|---|---|
| O-21 | **Thiếu route guard cho vai trò group**: ẩn menu nhưng vẫn mở được Stock In/Add/Suppliers/Stock Out bằng URL; API trả 200. Merchant thì bị chặn đúng → hành vi không nhất quán. Cần QA thử với group có merchant bật kho xem có tạo/xem được phiếu không | **Nghi lỗi phân quyền (High)** — cần xác minh |
| O-22 | Item Management vẫn hiện cột **Warehouse Stock** và nút **Stock History** cho merchant chưa bật Inventory Support | Câu hỏi nghiệp vụ (thấp) |

### Hạn chế dữ liệu test
- Cả 2 tài khoản group/merchant hiện có đều **không gắn merchant đã bật Inventory Support** → chưa test được luồng kho từ góc nhìn group/merchant.
- Cần thêm: (1) tài khoản **merchant** của merchant đã bật kho (vd merchant-demo-2), (2) tài khoản **group** của group có merchant bật kho (vd Group QA 01), (3) tài khoản user có access level "Warehouse Admin" (không phải admin toàn quyền).

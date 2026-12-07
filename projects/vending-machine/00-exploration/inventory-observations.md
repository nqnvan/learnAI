# Ghi chép khám phá — Inventory (Warehouse) trên UAT

- Môi trường: https://pacific-fsp-uat.styl.solutions/ (CMS v1.12.0.153)
- Tài khoản dùng: vai trò admin (xem `.secrets/`, không ghi thông tin đăng nhập ở đây)
- Ngày khám phá: 2026-12-06
- Người thực hiện: Điều phối viên (khám phá chỉ đọc — không tạo/sửa/xóa dữ liệu)

## 1. Menu Inventory

| Màn hình | Route | Ghi chú |
|---|---|---|
| Item Management | `/CMS/machine/items` | Danh sách item theo merchant, có cột **Warehouse Stock** (tổng tồn + batch, Rem, Exp), nút Edit / Delete / **Stock History** |
| Suppliers | `/CMS/inventory/suppliers` | Danh mục nhà cung cấp |
| Stock In | `/CMS/inventory` | Danh sách phiếu nhập (SI-…, RET-…) |
| Stock In – Add | `/CMS/inventory/add` | Form tạo phiếu nhập |
| Stock Out | `/CMS/inventory/sellout/list` | Danh sách phiếu xuất (SO-…) |

## 2. Stock In — danh sách
- Bộ lọc: Batch/Invoice No., Merchant Group, Merchant, Type, Status, Receipt Date From/To, Item, Supplier, Operator.
- Cột: Batch No., Receipt Date, Merchant, Merchant Group, Supplier, Performed By, Type, Items (tên + số lượng + hạn dùng), Status, Action.
- Trạng thái thấy được: `Completed`, `Pending` (có nút **Approve / Cancel**), `Cancelled`.
- Tiền tố số phiếu: `SI-yyyyMMdd-nnnn` (nhập), `RET-yyyyMMdd-nnnn` (Operator Return — hàng trả từ máy về kho).
- Số lượng trên danh sách = **số còn lại (Remaining)** của batch, không phải số nhập ban đầu (vd SI-20261127-0002 nhập 103, danh sách hiện 59).
- Tổng 57 phiếu (20/trang).

## 3. Stock In — form thêm (`/CMS/inventory/add`)
- Trường: Merchant, Type *, Batch/Invoice No. (để trống → tự sinh), Date *, Time *, Supplier (mặc định None), Description.
- **Type phụ thuộc Merchant**: chọn Type khi chưa chọn Merchant → toast "Please choose a Merchant first.".
- Danh sách Type (merchant-demo-2): demo stock in type, demo stock in type 1, demo create custom type 3, custom type stock in 3, **Purchase In**, **Operator Return**, **+ Create new type…** (cho phép tạo type tùy biến ngay trong form).
- Hộp thoại Add Item: tìm item; SKU/UPC/EAN, Item Name, Unit Price, Quantity (Carton), Unit Per Carton, Loose Quantity, Total Quantity (hệ thống tự tính), Expiry Date.
- Bảng item trống → "Please add at least 1 item to submit."

## 4. Item Management — Stock History (coca 1 / merchant-demo-2)
- Cột: Date, Type, Quantity, Receipt #, Supplier, Performed By, Collected By. 23 dòng.
- Loại giao dịch: Purchase In, custom stock-in types, Operator Return, **Write Off** (đi kèm RET và SO), Withdraw, custom stock-out types.
- Warehouse Stock hiển thị **274** = tổng Remaining các batch (78+102+9+0+59+13+11+1+1).

## 5. Quan sát / nghi vấn (cần BA xác nhận, QA kiểm tra lại)

| # | Quan sát | Mức nghi ngờ |
|---|---|---|
| O-01 | Hộp thoại "Change Password" hiện lại **mỗi lần tải trang** sau khi đã bấm Skip | Bug UX (thấp–TB) |
| O-02 | Trường **Merchant** trong form Stock In là bắt buộc trên thực tế nhưng không có dấu `*` | Bug UI (thấp) |
| O-03 | **Đối soát tồn kho coca 1 lệch**: theo ledger Stock History, Nhập (6+13+103+6+6+24+11+102+100 = 371) − Xuất (Withdraw 87 + stock-out tùy biến 20 + Write Off 21 = 128) = **243**, nhưng Warehouse Stock = **274** (lệch 31). Nếu Write Off trong phiếu RET không trừ kho thì vẫn = 256. Cần làm rõ ngữ nghĩa Quantity của Operator Return / Write Off | **Nghi bug nghiêm trọng (High)** — cần xác nhận quy tắc |
| O-04 | Phiếu **SI-20261130-0001** hiện **0 pcs** nhưng vẫn `Completed` — đúng nếu đã xuất hết (ledger nhập 6), nhưng cần xác nhận hiển thị Remaining thay vì số nhập có gây hiểu nhầm | Câu hỏi nghiệp vụ |
| O-05 | Batch SI-20261127-0001 hạn dùng **2026-11-28 (đã hết hạn)** vẫn còn 13 và vẫn tính vào Warehouse Stock; trong khi các batch mới hơn đã bị Withdraw trước → cần xác nhận quy tắc xuất **FIFO/FEFO** và xử lý hàng hết hạn | Nghi bug / câu hỏi nghiệp vụ |
| O-06 | Giờ trên danh sách khác giờ trong Stock History cho cùng phiếu (RET-20261127-0001: danh sách 15:39, history 14:40:17; RET-20261127-0002 15:35 nằm sau phiếu 14:33) — nghi lệch "Receipt date" (người dùng nhập) với "created at"; sắp xếp danh sách không theo thời gian | Câu hỏi / bug thấp |
| O-07 | Số phiếu **trùng giữa các merchant** (SI-20261127-0001 có ở merchant-demo-1 và merchant-demo-2) — cần xác nhận số phiếu là duy nhất theo merchant hay toàn hệ thống | Câu hỏi nghiệp vụ |
| O-08 | Type tùy biến cho phép tên rất dài/vô nghĩa ("mmmmmmmmmmmmmmmmmmmmmmmmmmm") — thiếu giới hạn độ dài/kiểm tra trùng? | Bug validation thấp |
| O-09 | Phiếu RET (Operator Return) có trạng thái `Pending` cần Approve — các loại SI khác có quy trình duyệt không? Ai được duyệt? | Câu hỏi nghiệp vụ / phân quyền |
| O-10 | Cột Merchant Group trong Item Management hầu hết hiển thị "Group A1 - edit" cho merchant khác nhau; một số item không có group ("-") | Cần kiểm tra dữ liệu |

## 6. Suppliers — chi tiết form (bổ sung 2026-12-06)
- Danh sách: lọc Merchant Group, Merchant, Supplier Name, Status; cột Code, Name, Merchant, Merchant Group, Status, Edit. Hiện 5 supplier (coca/aquafina — merchant-demo-1; coca cola/pepsi — merchant-demo-2; coca company — VendingNormal_V11_3). Không có nút xóa.
- **Add Supplier** (dialog): Merchant (không có `*`), Supplier Code *, Supplier Name *. Không có thông tin liên hệ/địa chỉ/mã số thuế/điều khoản thanh toán.
- **Update Supplier** (dialog): Merchant (bị khóa), Supplier Code *, Supplier Name *, toggle Active.

| # | Quan sát | Loại |
|---|---|---|
| O-23 | Supplier chỉ có Code + Name — thiếu thông tin liên hệ, địa chỉ, mã số thuế so với nghiệp vụ mua hàng thực tế | Khoảng trống chức năng (chờ proposal) |
| O-24 | Add Supplier: Merchant không đánh dấu bắt buộc — cần thử lưu khi bỏ trống | Cần test |

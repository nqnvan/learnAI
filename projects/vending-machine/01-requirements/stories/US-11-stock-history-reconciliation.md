# US-11 — Item Management: Stock History (ledger) & đối soát tồn
- **Ưu tiên**: Must
- **Trạng thái**: **Draft** — chặn bởi Q-10 (dòng nào được ghi vào ledger, dấu/ngữ nghĩa Quantity của RET và Write Off). Suy ra từ UI — chờ đối chiếu proposal Q-01.
- **Liên quan**: PRD BR-13, BR-21, BR-23; nút Stock History trong `/CMS/machine/items`; quyền P-03 View Inventory Transaction of Item; US-06, US-09, US-10; O-03, O-06

## Story
Là **quản lý kho / kiểm toán nội bộ**, tôi muốn **xem toàn bộ lịch sử biến động kho của một item và đối chiếu được với tồn hiện tại** để **phát hiện sai lệch và truy vết từng đơn vị hàng tới phiếu, nhà cung cấp và người nhận**.

## Acceptance Criteria
- **AC-11-01** [Quan sát]: Given có quyền View Inventory Transaction of Item When bấm Stock History của item Then hiển thị bảng Date, Type, Quantity, Receipt #, Supplier, Performed By, Collected By của item đó trong merchant đó.
- **AC-11-02** [Quan sát]: Given item có giao dịch Purchase In, type IN tùy biến, Operator Return, Write Off, Withdraw, type OUT tùy biến When xem Then mỗi loại xuất hiện với Type đúng tên.
- **AC-11-03** [Giả định A-25]: Given phiếu nhập/xuất Completed When xem Stock History Then Date = Receipt Date + Time của phiếu (trùng với danh sách — O-06); sắp xếp mặc định Date giảm dần.
- **AC-11-04** [Giả định A-25]: Given dòng nhập Then Quantity hiển thị dương; dòng xuất (Withdraw, Write Off, OUT tùy biến) hiển thị âm (hoặc có cột chiều rõ ràng).
- **AC-11-05** [Giả định A-25]: Given dòng Purchase In có supplier Then cột Supplier hiển thị tên; dòng Withdraw Then Collected By = Operator của phiếu SO.
- **AC-11-06** [Chờ Q-10]: Given phiếu SO/RET `Pending` hoặc `Cancelled` When xem Stock History Then **[chờ Q-10: không có dòng / có dòng kèm trạng thái]**.
- **AC-11-07** [Chờ Q-10]: Given item test do QA tạo (tồn ban đầu 0) và chuỗi thao tác: Purchase In 100 → SO Withdraw 30 Approve → SO Write Off 5 Approve → SO 10 Cancel → RET (R, W) Approve When tính Σ nhập − Σ xuất từ Stock History theo công thức chốt ở Q-10 Then bằng Warehouse Stock và bằng Σ Rem các batch (sai lệch = 0).
- **AC-11-08** [Chờ Q-10]: Given dữ liệu coca 1 / merchant-demo-2 When đối soát (ledger 371 nhập − 128 xuất = 243 so với Warehouse Stock 274, lệch 31 — O-03) Then nếu sau khi chốt Q-10 vẫn lệch → ghi bug High kèm phép tính và danh sách phiếu.
- **AC-11-09** [Giả định A-25]: Given item có > 20 dòng lịch sử When xem Then có phân trang hoặc cuộn, tổng số dòng đúng (coca 1 hiện 23 dòng).
- **AC-11-10** [Giả định A-25]: Given bấm Receipt # When click Then mở chi tiết phiếu tương ứng (nếu UI hỗ trợ — QA ghi nhận).
- **AC-11-11** [Chờ Q-22 ở US-14]: Phạm vi dữ liệu Stock History theo vai trò kiểm ở US-14.

## Quy tắc nghiệp vụ
- BR-13 (chờ Q-10), BR-21, BR-23.

## Dữ liệu / trường thông tin
| Trường | Kiểu | Ghi chú |
|---|---|---|
| Date | datetime | Receipt Date + Time (A-25) |
| Type | text | Tên type hệ thống/tùy biến |
| Quantity | integer có dấu | Chờ Q-10 cho RET/Write Off |
| Receipt # | text | SI/RET/SO |
| Supplier | text | Chỉ dòng nhập có supplier |
| Performed By | user | Người tạo (hoặc người duyệt? — chờ Q-15) |
| Collected By | user | Operator của SO (A-25) |

## Yêu cầu phi chức năng
- Hiệu năng: ≤ 3 s với ≤ 500 dòng (A-30).
- Toàn vẹn: ledger bất biến (không sửa/xóa dòng); mọi thay đổi Remaining phải có dòng ledger tương ứng.

## Giả định (chờ xác nhận Q-xx)
- (A-25) Date = Receipt Date + Time; dấu Quantity; Collected By = Operator — chờ Q-25
- (A-15) Performed By = người tạo phiếu — chờ Q-15

## Câu hỏi mở
- **Q-10 — Chặn: Có**
- Q-15, Q-25, Q-30 — Chặn: Không

## Lịch sử thay đổi
| Ngày | Thay đổi | Người |
|---|---|---|
| 2026-12-06 | Tạo story (Draft — chờ Q-10) | ba |
